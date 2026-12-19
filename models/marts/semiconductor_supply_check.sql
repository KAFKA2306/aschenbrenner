{{ config(enabled=var('semiconductor_snapshot', none) is not none) }}

with issuers(entity_id) as (
    values ('US:MU'), ('sk-hynix')
), gold as (
    select unnest(backlog) as item
    from read_json(
        '{{ var("semiconductor_snapshot", "") | replace("'", "''") }}',
        columns = {backlog: 'JSON[]'}
    )
), eligible as (
    select
        i.entity_id,
        try_cast(g.item->>'period_end' as date) as period_end,
        try_cast(g.item->>'published_at' as date) as published_at,
        g.item->>'record_id' as record_id,
        g.item->>'source_url' as source_url,
        g.item->>'source_locator' as source_locator,
        g.item->>'definition' as definition,
        g.item->>'unit' as unit,
        g.item->>'currency' as currency,
        try_cast(g.item->>'value' as decimal(30, 6)) as amount
    from gold g
    join issuers i on (g.item->>'entity_id') = i.entity_id
    where (g.item->>'quality_flag') = 'primary_source_extracted'
        and (g.item->>'metric') = 'capex_commitment'
        and (g.item->>'segment') = 'consolidated_ppe'
        and (g.item->>'end_market') = 'unknown'
        and (g.item->>'basis') = 'reported'
        and (g.item->>'frequency') = 'quarter'
        and try_cast(g.item->>'published_at' as date) <= date '{{ var("semiconductor_as_of", "") }}'
        and try_cast(g.item->>'period_end' as date) <= try_cast(g.item->>'published_at' as date)
), latest as (
    select distinct *
    from eligible
    qualify published_at = max(published_at) over (partition by entity_id, period_end)
), quarters as (
    select
        *,
        count(*) over (partition by entity_id, period_end) as records_in_quarter,
        dense_rank() over (partition by entity_id order by period_end desc) as quarter_rank
    from latest
    qualify row_number() over (
        partition by entity_id, period_end
        order by record_id, source_url, source_locator, definition, unit, currency, amount
    ) = 1
), pairs as (
    select
        i.entity_id,
        c.period_end,
        p.period_end as previous_period_end,
        c.published_at,
        p.published_at as previous_published_at,
        c.amount,
        p.amount as previous_amount,
        c.currency,
        c.unit,
        c.record_id,
        p.record_id as previous_record_id,
        c.source_url,
        c.source_locator,
        p.source_url as previous_source_url,
        p.source_locator as previous_source_locator,
        case
            when c.period_end is null or p.period_end is null then 'missing_observation'
            when c.records_in_quarter <> 1 or p.records_in_quarter <> 1 then 'ambiguous_observation'
            when date_diff('day', p.period_end, c.period_end) not between 70 and 110
                then 'nonadjacent_quarters'
            when nullif(c.currency, '') is null or nullif(c.unit, '') is null
                or nullif(c.definition, '') is null
                or c.currency is distinct from p.currency or c.unit is distinct from p.unit
                or c.definition is distinct from p.definition then 'incompatible_basis'
            when nullif(c.source_url, '') is null or nullif(p.source_url, '') is null
                or nullif(c.source_locator, '') is null or nullif(p.source_locator, '') is null
                or nullif(c.record_id, '') is null or nullif(p.record_id, '') is null
                then 'missing_provenance'
            when c.amount is null or c.amount < 0 or p.amount is null or p.amount <= 0
                then 'invalid_amount'
            else 'comparable'
        end as comparison_status
    from issuers i
    left join quarters c on i.entity_id = c.entity_id and c.quarter_rank = 1
    left join quarters p on i.entity_id = p.entity_id and p.quarter_rank = 2
)
select
    *,
    case when comparison_status = 'comparable'
        then round(100 * (amount - previous_amount) / previous_amount, 4)
    end as quarter_over_quarter_pct
from pairs
order by entity_id, record_id, previous_record_id
