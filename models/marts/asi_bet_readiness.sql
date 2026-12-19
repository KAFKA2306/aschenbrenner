with bets as (
    select * from {{ ref('asi_bet') }}
),
claims as (
    select
        bet_id,
        count(*) as claim_count,
        count(*) filter (where evidence_status = 'confirmed_primary') as claim_confirmed_primary_count,
        count(*) filter (where evidence_status = 'partial_primary') as claim_partial_primary_count,
        count(*) filter (where evidence_status = 'indirect_primary') as claim_indirect_primary_count,
        count(*) filter (where evidence_status = 'external_claim') as claim_external_claim_count,
        count(*) filter (where evidence_status = 'inference') as claim_inference_count,
        count(*) filter (where evidence_status = 'unconfirmed') as claim_unconfirmed_count,
        count(*) filter (where evidence_status <> 'confirmed_primary') as claim_open_count
    from {{ ref('asi_bet_claims') }}
    group by bet_id
),
falsifiers as (
    select
        bet_id,
        count(*) as falsifier_count,
        count(*) filter (where falsifier_status = 'open') as open_falsifier_count,
        count(*) filter (where falsifier_status = 'triggered') as triggered_falsifier_count,
        count(*) filter (where falsifier_status = 'cleared') as cleared_falsifier_count
    from {{ ref('asi_bet_falsifiers') }}
    group by bet_id
),
links as (
    select
        bet_id,
        count(distinct theme_id) as linked_theme_count,
        count(distinct claim_id) as linked_claim_count
    from {{ ref('theme_bet_links') }}
    group by bet_id
),
joined as (
    select
        b.bet_id,
        b.status,
        b.decision_cutoff,
        b.statement,
        b.source_anchors,
        b.what_would_refute,
        b.next_review_trigger,
        b.research_note,
        coalesce(c.claim_count, 0) as claim_count,
        coalesce(c.claim_confirmed_primary_count, 0) as claim_confirmed_primary_count,
        coalesce(c.claim_partial_primary_count, 0) as claim_partial_primary_count,
        coalesce(c.claim_indirect_primary_count, 0) as claim_indirect_primary_count,
        coalesce(c.claim_external_claim_count, 0) as claim_external_claim_count,
        coalesce(c.claim_inference_count, 0) as claim_inference_count,
        coalesce(c.claim_unconfirmed_count, 0) as claim_unconfirmed_count,
        coalesce(c.claim_open_count, 0) as claim_open_count,
        coalesce(f.falsifier_count, 0) as falsifier_count,
        coalesce(f.open_falsifier_count, 0) as open_falsifier_count,
        coalesce(f.triggered_falsifier_count, 0) as triggered_falsifier_count,
        coalesce(f.cleared_falsifier_count, 0) as cleared_falsifier_count,
        coalesce(l.linked_theme_count, 0) as linked_theme_count,
        coalesce(l.linked_claim_count, 0) as linked_claim_count
    from bets b
    left join claims c using (bet_id)
    left join falsifiers f using (bet_id)
    left join links l using (bet_id)
),
graded as (
    select
        *,
        case
            when claim_confirmed_primary_count > 0 then 'primary_present'
            when claim_partial_primary_count + claim_indirect_primary_count > 0
                then 'partial_or_indirect_primary_only'
            when claim_external_claim_count > 0 then 'external_claim_only'
            else 'unconfirmed_only'
        end as primary_evidence_grade,
        (claim_confirmed_primary_count >= 1 and falsifier_count >= 1) as evidence_ready_for_confirmation
    from joined
)
select
    bet_id,
    status,
    decision_cutoff,
    statement,
    source_anchors,
    what_would_refute,
    next_review_trigger,
    research_note,
    claim_count,
    claim_confirmed_primary_count,
    claim_partial_primary_count,
    claim_indirect_primary_count,
    claim_external_claim_count,
    claim_inference_count,
    claim_unconfirmed_count,
    claim_open_count,
    falsifier_count,
    open_falsifier_count,
    triggered_falsifier_count,
    cleared_falsifier_count,
    linked_theme_count,
    linked_claim_count,
    primary_evidence_grade,
    evidence_ready_for_confirmation,
    claim_open_count as open_evidence_gap_count,
    (
        status = '確認済み'
        and not evidence_ready_for_confirmation
    ) as has_status_evidence_conflict,
    case
        when status = '反証' then 'refuted'
        when status = '終了' then 'closed'
        when status = '確認済み' and evidence_ready_for_confirmation
            then 'confirmed_direction_hypothesis'
        else 'direction_hypothesis_live'
    end as readiness
from graded
