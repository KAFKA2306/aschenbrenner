select
    a.application_id,
    a.hypothesis_id,
    a.subject,
    a.alternative,
    a.information_cutoff,
    a.source_uri,
    h.required_observation,
    h.falsifier,
    a.confirmed_and_missing,
    a.observation_status,
    a.next_document,
    a.flip_condition,
    case
        when a.observation_status = 'available' then 'requires_evaluation'
        else 'hold'
    end as readiness
from {{ ref('hypothesis_applications') }} a
join {{ ref('causal_hypotheses') }} h using (hypothesis_id)
