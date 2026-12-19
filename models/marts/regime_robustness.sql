select
    question_id,
    count(distinct scenario_id) as regimes_present,
    count(*) filter (where verdict = 'candidate_requires_evidence') as candidate_regimes,
    count(*) filter (where verdict = 'refuted') as refuted_regimes,
    case
        when count(*) filter (where verdict = 'refuted') > 0 then 'refuted'
        when count(*) = 3 and count(distinct scenario_id) = 3
            and count(currency) = 3 and count(distinct currency) = 1
            and count(discount_bps) = 3 and count(distinct discount_bps) = 1
            and count(*) filter (where verdict = 'candidate_requires_evidence') = 3
        then 'robust_candidate_requires_evidence'
        else 'needs_evidence'
    end as verdict
from {{ ref('relative_decision') }}
group by question_id
