select 'asi_bet: every bet needs at least one claim and one open falsifier' as failure
from {{ ref('asi_bet') }} b
left join (
    select bet_id, count(*) as n
    from {{ ref('asi_bet_claims') }}
    group by bet_id
) c using (bet_id)
left join (
    select bet_id, count(*) filter (where falsifier_status = 'open') as open_n
    from {{ ref('asi_bet_falsifiers') }}
    group by bet_id
) f using (bet_id)
where coalesce(c.n, 0) = 0 or coalesce(f.open_n, 0) = 0
union all
select 'asi_bet_claims: supporting observations, falsifier, next source, and next check must be explicit' as failure
from {{ ref('asi_bet_claims') }}
where nullif(trim(supporting_observations), '') is null
   or nullif(trim(falsify_condition), '') is null
   or nullif(trim(next_primary_source), '') is null
   or nullif(trim(next_check), '') is null
union all
select 'asi_bet_claims: every claim needs at least one linked falsifier' as failure
from {{ ref('asi_bet_claims') }} c
where not exists (
    select 1 from {{ ref('asi_bet_falsifiers') }} f
    where f.linked_claim_id = c.claim_id
)
union all
select 'asi_bet: next_check and bet metadata must not pin fabricated arrival dates' as failure
from {{ ref('asi_bet_claims') }}
where regexp_matches(next_check, '[0-9]{4}-[0-9]{2}-[0-9]{2}')
union all
select 'asi_bet: bet metadata must not assert probabilities' as failure
from {{ ref('asi_bet') }}
where contains(statement, '%') or contains(statement, '確率')
   or contains(what_would_refute, '%') or contains(what_would_refute, '確率')
   or contains(next_review_trigger, '%') or contains(next_review_trigger, '確率')
   or contains(source_anchors, '%') or contains(source_anchors, '確率')
union all
select 'asi_bet_claims: percentages or probabilities must carry Letter 5/original-source provenance' as failure
from {{ ref('asi_bet_claims') }}
where (
       contains(label, '%') or contains(label, '確率')
    or contains(claim, '%') or contains(claim, '確率')
    or contains(supporting_observations, '%') or contains(supporting_observations, '確率')
    or contains(falsify_condition, '%') or contains(falsify_condition, '確率')
    or contains(next_primary_source, '%') or contains(next_primary_source, '確率')
    or contains(next_check, '%') or contains(next_check, '確率')
) and not (
    contains(supporting_observations, 'Letter 5') or contains(supporting_observations, '原典') or contains(supporting_observations, '一次開示')
    or contains(falsify_condition, 'Letter 5') or contains(falsify_condition, '原典') or contains(falsify_condition, '一次開示')
)
union all
select 'asi_bet_falsifiers: percentages or probabilities must carry Letter 5/original-source provenance' as failure
from {{ ref('asi_bet_falsifiers') }}
where (contains(falsifier, '%') or contains(falsifier, '確率'))
  and not (contains(falsifier, 'Letter 5') or contains(falsifier, '原典') or contains(falsifier, '一次開示'))
union all
select 'asi_bet_readiness: claim and falsifier counts must reconcile with seeds' as failure
from {{ ref('asi_bet_readiness') }} r
left join (
    select
        bet_id,
        count(*) as n,
        count(*) filter (where evidence_status = 'confirmed_primary') as confirmed_n,
        count(*) filter (where evidence_status = 'partial_primary') as partial_n,
        count(*) filter (where evidence_status = 'indirect_primary') as indirect_n,
        count(*) filter (where evidence_status = 'external_claim') as external_n,
        count(*) filter (where evidence_status = 'inference') as inference_n,
        count(*) filter (where evidence_status = 'unconfirmed') as unconfirmed_n
    from {{ ref('asi_bet_claims') }}
    group by bet_id
) c using (bet_id)
left join (
    select
        bet_id,
        count(*) as n,
        count(*) filter (where falsifier_status = 'open') as open_n,
        count(*) filter (where falsifier_status = 'triggered') as triggered_n,
        count(*) filter (where falsifier_status = 'cleared') as cleared_n
    from {{ ref('asi_bet_falsifiers') }}
    group by bet_id
) f using (bet_id)
where r.claim_count <> coalesce(c.n, 0)
   or r.claim_confirmed_primary_count <> coalesce(c.confirmed_n, 0)
   or r.claim_partial_primary_count <> coalesce(c.partial_n, 0)
   or r.claim_indirect_primary_count <> coalesce(c.indirect_n, 0)
   or r.claim_external_claim_count <> coalesce(c.external_n, 0)
   or r.claim_inference_count <> coalesce(c.inference_n, 0)
   or r.claim_unconfirmed_count <> coalesce(c.unconfirmed_n, 0)
   or r.falsifier_count <> coalesce(f.n, 0)
   or r.open_falsifier_count <> coalesce(f.open_n, 0)
   or r.triggered_falsifier_count <> coalesce(f.triggered_n, 0)
   or r.cleared_falsifier_count <> coalesce(f.cleared_n, 0)
union all
select 'asi_bet_readiness: confirmed status requires direct primary claim evidence and a falsifier' as failure
from {{ ref('asi_bet_readiness') }}
where has_status_evidence_conflict
   or (status = '確認済み' and not evidence_ready_for_confirmation)
   or (readiness = 'confirmed_direction_hypothesis'
       and (claim_confirmed_primary_count < 1 or falsifier_count < 1 or status <> '確認済み'))
   or (evidence_ready_for_confirmation and claim_confirmed_primary_count < 1)
union all
select 'asi_bet_readiness: one row per bet' as failure
from (
    select
        (select count(*) from {{ ref('asi_bet') }}) as bet_rows,
        (select count(*) from {{ ref('asi_bet_readiness') }}) as readiness_rows
) x
where x.bet_rows <> x.readiness_rows
union all
select 'asi_bet_claim_status: evidence flags must match evidence_status and block confirmation' as failure
from {{ ref('asi_bet_claim_status') }}
where (evidence_status = 'unconfirmed'
        and (is_confirmed_primary or not is_unconfirmed or not blocks_bet_confirmation))
   or (evidence_status = 'confirmed_primary'
        and (not is_confirmed_primary or is_unconfirmed or blocks_bet_confirmation))
   or (evidence_status in ('partial_primary', 'indirect_primary')
        and (is_confirmed_primary or is_unconfirmed or not is_partial_or_indirect_primary or not blocks_bet_confirmation))
   or (evidence_status not in ('unconfirmed', 'confirmed_primary', 'partial_primary', 'indirect_primary')
        and (is_confirmed_primary or is_unconfirmed or is_partial_or_indirect_primary or not blocks_bet_confirmation))
   or open_falsifier_count > falsifier_count
union all
select 'theme_bet_links: unknown theme, bet, or claim, mismatched claim bet, or duplicate link' as failure
from {{ ref('theme_bet_links') }} l
left join {{ ref('themes') }} t on l.theme_id = t.theme_id
left join {{ ref('asi_bet') }} b on l.bet_id = b.bet_id
left join {{ ref('asi_bet_claims') }} c on l.claim_id = c.claim_id
where t.theme_id is null
   or b.bet_id is null
   or c.claim_id is null
   or c.bet_id <> l.bet_id
   or (l.theme_id, l.bet_id, l.claim_id) in (
       select theme_id, bet_id, claim_id
       from {{ ref('theme_bet_links') }}
       group by theme_id, bet_id, claim_id
       having count(*) > 1
   )
union all
select 'theme_bet_links: every theme needs at least one ASI bet claim link' as failure
from {{ ref('themes') }} t
where not exists (
    select 1 from {{ ref('theme_bet_links') }} l
    where l.theme_id = t.theme_id
)
union all
select 'theme_bet_links: bet layer must not auto-rank themes; themes.csv rank stays authoritative' as failure
from {{ ref('themes') }} t
join {{ ref('theme_radar') }} r using (theme_id)
where t.rank <> r.rank
