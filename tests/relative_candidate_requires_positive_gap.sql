select question_id
from {{ ref('relative_decision') }}
where verdict = 'candidate_requires_evidence'
    and (target_gap is null or alternative_gap is null
        or target_gap <= 0 or target_gap <= alternative_gap)
