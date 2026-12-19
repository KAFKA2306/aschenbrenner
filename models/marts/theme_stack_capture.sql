select
    r.role_id,
    r.theme_id,
    t.name as theme_name,
    t.rank as theme_rank,
    t.status as theme_status,
    r.stack_layer,
    r.role,
    r.mechanism,
    r.evidence_status,
    r.evidence_status = 'confirmed_primary' as is_confirmed_primary,
    r.evidence_status in ('partial_primary', 'indirect_primary') as is_partial_or_indirect_primary,
    r.evidence_status = 'unconfirmed' as is_unconfirmed,
    r.evidence_status <> 'confirmed_primary' as blocks_theme_confirmation
from {{ ref('theme_stack_roles') }} r
join {{ ref('themes') }} t using (theme_id)
