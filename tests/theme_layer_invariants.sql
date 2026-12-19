select 'themes: ranks must be unique and contiguous from 1' as failure
from (
    select count(*) as n, count(distinct rank) as distinct_ranks,
        min(rank) as min_rank, max(rank) as max_rank
    from {{ ref('themes') }}
) t
where t.n = 0 or t.distinct_ranks <> t.n or t.min_rank <> 1 or t.max_rank <> t.n
union all
select 'themes: every theme needs stack roles and all four profit-migration roles' as failure
from {{ ref('themes') }} t
where (
    select count(distinct role)
    from {{ ref('theme_stack_roles') }} r
    where r.theme_id = t.theme_id
) <> 4
union all
select 'themes: every theme needs observables, falsifiers, and knowledge links' as failure
from {{ ref('themes') }} t
left join (select theme_id, count(*) as n from {{ ref('theme_observables') }} group by theme_id) o using (theme_id)
left join (select theme_id, count(*) as n from {{ ref('theme_falsifiers') }} group by theme_id) f using (theme_id)
left join (select theme_id, count(*) as n from {{ ref('theme_knowledge_links') }} group by theme_id) l using (theme_id)
where coalesce(o.n, 0) = 0 or coalesce(f.n, 0) = 0 or coalesce(l.n, 0) = 0
union all
select 'theme_falsifiers: every theme needs at least one open falsifier' as failure
from {{ ref('themes') }} t
where not exists (
    select 1 from {{ ref('theme_falsifiers') }} f
    where f.theme_id = t.theme_id and f.falsifier_status = 'open'
)
union all
select 'theme_observables: why, confirm, falsify, next source, and next check must be explicit' as failure
from {{ ref('theme_observables') }}
where nullif(trim(why_it_matters), '') is null
   or nullif(trim(confirm_condition), '') is null
   or nullif(trim(falsify_condition), '') is null
   or nullif(trim(next_primary_source), '') is null
   or nullif(trim(next_check), '') is null
union all
select 'theme_observable_status: unconfirmed/partial/claim observables must stay explicitly not confirmed' as failure
from {{ ref('theme_observable_status') }}
where (evidence_status = 'unconfirmed'
        and (is_confirmed_primary or not is_unconfirmed or not blocks_theme_confirmation))
   or (evidence_status = 'confirmed_primary'
        and (not is_confirmed_primary or is_unconfirmed or blocks_theme_confirmation))
   or (evidence_status not in ('unconfirmed', 'confirmed_primary')
        and (is_confirmed_primary or is_unconfirmed or not blocks_theme_confirmation))
union all
select 'theme_readiness: observable status counts must reconcile with seed' as failure
from {{ ref('theme_readiness') }} r
left join (
    select theme_id,
        count(*) as n,
        count(*) filter (where evidence_status = 'unconfirmed') as unconfirmed_n,
        count(*) filter (where evidence_status = 'confirmed_primary') as confirmed_n
    from {{ ref('theme_observables') }}
    group by theme_id
) o using (theme_id)
where r.observable_count <> coalesce(o.n, 0)
   or r.observable_unconfirmed_count <> coalesce(o.unconfirmed_n, 0)
   or r.observable_confirmed_primary_count <> coalesce(o.confirmed_n, 0)
union all
select 'theme_readiness: confirmed status requires direct evidence' as failure
from {{ ref('theme_readiness') }}
where has_status_evidence_conflict
union all
select 'theme_radar: confirmed readiness requires evidence' as failure
from {{ ref('theme_radar') }}
where readiness = 'confirmed_theme_requires_company_verification'
  and (
      observable_confirmed_primary_count < 1
      or stack_confirmed_primary_count + stack_partial_primary_count < 1
  )
union all
select 'theme_radar: one row per theme' as failure
from (
    select
        (select count(*) from {{ ref('themes') }}) as theme_rows,
        (select count(*) from {{ ref('theme_radar') }}) as radar_rows
) x
where x.theme_rows <> x.radar_rows
union all
select 'theme_falsifiers: linked observable must belong to the same theme' as failure
from {{ ref('theme_falsifiers') }} f
left join {{ ref('theme_observables') }} o
    on f.linked_observable_id = o.observable_id
where o.observable_id is null or o.theme_id <> f.theme_id
union all
select 'theme_knowledge_links: unknown target or duplicate link' as failure
from {{ ref('theme_knowledge_links') }} l
left join {{ ref('causal_hypotheses') }} h
    on l.target_kind = 'hypothesis' and l.target_id = h.hypothesis_id
left join {{ ref('constraint_nodes') }} n
    on l.target_kind = 'constraint_node' and l.target_id = n.constraint_node_id
left join {{ ref('hypothesis_applications') }} a
    on l.target_kind = 'application' and l.target_id = a.application_id
where (l.target_kind = 'hypothesis' and h.hypothesis_id is null)
   or (l.target_kind = 'constraint_node' and n.constraint_node_id is null)
   or (l.target_kind = 'application' and a.application_id is null)
   or (l.theme_id, l.target_kind, l.target_id) in (
       select theme_id, target_kind, target_id
       from {{ ref('theme_knowledge_links') }}
       group by theme_id, target_kind, target_id
       having count(*) > 1
   )
union all
select 'theme_distribution: every theme needs one complete free-distribution row' as failure
from {{ ref('themes') }} t
left join {{ ref('theme_distribution') }} d using (theme_id)
where d.theme_id is null
   or nullif(trim(d.scarce_function), '') is null
   or nullif(trim(d.payer_and_paid_outcome), '') is null
   or nullif(trim(d.free_distributor), '') is null
   or nullif(trim(d.free_distribution_route), '') is null
   or nullif(trim(d.remaining_moat), '') is null
   or nullif(trim(d.next_primary_source), '') is null
union all
select 'theme_distribution: rows must belong to a known theme exactly once' as failure
from {{ ref('theme_distribution') }} d
left join {{ ref('themes') }} t using (theme_id)
where t.theme_id is null
   or (select count(*) from {{ ref('theme_distribution') }} x where x.theme_id = d.theme_id) <> 1
