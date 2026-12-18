select
    e.entity_id,
    e.constraint_node_id,
    e.role,
    n.hypothesis_id,
    n.description as constraint_description,
    h.mechanism,
    h.required_observation,
    h.falsifier,
    a.application_id,
    a.observation_status
from {{ ref('entity_constraints') }} e
join {{ ref('constraint_nodes') }} n using (constraint_node_id)
join {{ ref('causal_hypotheses') }} h using (hypothesis_id)
left join {{ ref('hypothesis_applications') }} a
    on h.hypothesis_id = a.hypothesis_id
    and e.entity_id in (a.subject, a.alternative)
