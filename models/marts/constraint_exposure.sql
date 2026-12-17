select
    e.entity_id,
    e.constraint_node_id,
    e.role,
    n.hypothesis_id,
    h.required_observation,
    h.falsifier
from {{ ref('entity_constraints') }} e
join {{ ref('constraint_nodes') }} n using (constraint_node_id)
join {{ ref('causal_hypotheses') }} h using (hypothesis_id)
