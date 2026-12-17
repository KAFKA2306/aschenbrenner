select
    question_id,
    subject,
    alternative,
    information_cutoff,
    rule_version,
    case
        when subject_price is null or alternative_price is null then 'hold'
        else 'requires_valuation'
    end as readiness
from {{ ref('comparison_inputs') }}
