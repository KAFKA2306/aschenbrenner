with regimes as (
    select unnest(['low', 'base', 'high']) as scenario_id
), comparisons as (
    select
        c.question_id,
        c.subject,
        c.alternative,
        r.scenario_id,
        c.information_cutoff as as_of_date,
        c.readiness as price_readiness,
        t.currency,
        t.discount_bps,
        t.gap_per_invested_unit as target_gap,
        a.gap_per_invested_unit as alternative_gap,
        t.readiness as target_readiness,
        a.readiness as alternative_readiness
    from {{ ref('comparison_readiness') }} c
    cross join regimes r
    left join {{ ref('valuation_gap') }} t
        on c.subject = t.entity_id and c.information_cutoff = t.as_of_date
        and r.scenario_id = t.scenario_id
    left join {{ ref('valuation_gap') }} a
        on c.alternative = a.entity_id
        and t.scenario_id = a.scenario_id
        and t.as_of_date = a.as_of_date
        and t.currency = a.currency
        and t.discount_bps = a.discount_bps
)
select * exclude (price_readiness), 0.0 as cash_gap,
    case
        when price_readiness = 'requires_valuation'
            and target_readiness = 'requires_comparison'
            and alternative_readiness = 'requires_comparison'
            and target_gap > 0 and target_gap > alternative_gap
        then 'candidate_requires_evidence'
        else 'hold'
    end as verdict
from comparisons
