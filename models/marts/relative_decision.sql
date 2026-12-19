with regimes as (
    select scenario_id from {{ ref('ai_scaling_regimes') }}
),
defeater_flags as (
    select
        question_id,
        bool_or(defeater_status = 'triggered_refuted') as defeater_refuted
    from {{ ref('defeaters') }}
    group by question_id
),
event_flags as (
    select
        question_id,
        bool_or(is_refuting_evidence) as event_refuted
    from {{ ref('int_evidence_events_as_of') }}
    group by question_id
),
reviews as (
    select
        question_id,
        review_status,
        close_reason,
        (review_status = 'active'
            and material_impact
            and uncertainty_open
            and new_evidence_expected
            and sustainable_cadence) as review_is_active
    from {{ ref('review_lifecycles') }}
),
comparisons as (
    select
        c.question_id,
        c.subject,
        c.alternative,
        r.scenario_id,
        c.information_cutoff as as_of_date,
        c.readiness as price_readiness,
        t.currency,
        t.discount_bps,
        t.valuation_basis,
        t.effective_months as target_effective_months,
        t.implied_moat_months as target_implied_moat_months,
        t.moat_surplus_months as target_moat_surplus_months,
        t.gap_per_invested_unit as target_gap,
        a.gap_per_invested_unit as alternative_gap,
        t.readiness as target_readiness,
        a.readiness as alternative_readiness,
        coalesce(df.defeater_refuted, false) or coalesce(ef.event_refuted, false) as is_refuted,
        coalesce(rv.review_status, 'active') as review_status,
        rv.close_reason,
        coalesce(rv.review_is_active, true) as review_is_active
    from {{ ref('comparison_readiness') }} c
    cross join regimes r
    left join defeater_flags df
        on c.question_id = df.question_id
    left join event_flags ef
        on c.question_id = ef.question_id
    left join reviews rv
        on c.question_id = rv.question_id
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
select
    * exclude (price_readiness),
    case
        when target_gap is not null and alternative_gap is not null
        then target_gap - alternative_gap
    end as cash_gap,
    case
        when is_refuted then 'refuted'
        when not review_is_active then 'needs_evidence'
        when price_readiness = 'requires_valuation'
            and target_readiness = 'requires_comparison'
            and alternative_readiness = 'requires_comparison'
            and target_gap > 0 and target_gap > alternative_gap
        then 'candidate_requires_evidence'
        else 'needs_evidence'
    end as verdict
from comparisons
