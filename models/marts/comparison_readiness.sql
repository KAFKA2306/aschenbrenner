select
    question_id,
    subject,
    alternative,
    information_cutoff,
    rule_version,
    case
        when isfinite(subject_price) and subject_price > 0
            and isfinite(alternative_price) and alternative_price > 0 then 'requires_valuation'
        else 'needs_evidence'
    end as readiness
from {{ ref('comparison_inputs') }}
