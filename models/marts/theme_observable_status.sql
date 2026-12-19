select
    o.observable_id,
    o.theme_id,
    t.name as theme_name,
    t.rank as theme_rank,
    t.status as theme_status,
    o.label,
    o.observable,
    o.why_it_matters,
    o.confirm_condition,
    o.falsify_condition,
    o.evidence_status,
    o.evidence_status = 'confirmed_primary' as is_confirmed_primary,
    o.evidence_status in ('partial_primary', 'indirect_primary') as is_partial_or_indirect_primary,
    o.evidence_status = 'unconfirmed' as is_unconfirmed,
    o.evidence_status <> 'confirmed_primary' as blocks_theme_confirmation,
    o.next_primary_source,
    o.next_check
from {{ ref('theme_observables') }} o
join {{ ref('themes') }} t using (theme_id)
