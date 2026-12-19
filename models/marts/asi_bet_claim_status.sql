select
    c.claim_id,
    c.bet_id,
    b.status as bet_status,
    b.decision_cutoff,
    c.label,
    c.claim,
    c.evidence_status,
    c.evidence_status = 'confirmed_primary' as is_confirmed_primary,
    c.evidence_status in ('partial_primary', 'indirect_primary') as is_partial_or_indirect_primary,
    c.evidence_status = 'external_claim' as is_external_claim,
    c.evidence_status = 'inference' as is_inference,
    c.evidence_status = 'unconfirmed' as is_unconfirmed,
    c.evidence_status <> 'confirmed_primary' as blocks_bet_confirmation,
    c.supporting_observations,
    c.falsify_condition,
    c.next_primary_source,
    c.next_check,
    coalesce(f.falsifier_count, 0) as falsifier_count,
    coalesce(f.open_falsifier_count, 0) as open_falsifier_count,
    coalesce(tl.linked_theme_count, 0) as linked_theme_count
from {{ ref('asi_bet_claims') }} c
join {{ ref('asi_bet') }} b using (bet_id)
left join (
    select
        linked_claim_id as claim_id,
        count(*) as falsifier_count,
        count(*) filter (where falsifier_status = 'open') as open_falsifier_count
    from {{ ref('asi_bet_falsifiers') }}
    group by linked_claim_id
) f using (claim_id)
left join (
    select
        claim_id,
        count(distinct theme_id) as linked_theme_count
    from {{ ref('theme_bet_links') }}
    group by claim_id
) tl using (claim_id)
