select
    question_id,
    subject,
    alternative,
    information_cutoff,
    rule_version,
    case
        when subject_price > 0 and alternative_price > 0 then 'requires_valuation'
        else 'hold'
    end as readiness
from {{ ref('comparison_inputs') }}
