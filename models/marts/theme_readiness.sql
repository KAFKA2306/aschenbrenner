with themes as (
    select * from {{ ref('themes') }}
),
stack as (
    select
        theme_id,
        count(*) as stack_role_count,
        count(*) filter (where role = 'beneficiary') as beneficiary_role_count,
        count(*) filter (where role = 'payer') as payer_role_count,
        count(*) filter (where role = 'substitute') as substitute_role_count,
        count(*) filter (where role = 'commoditized') as commoditized_role_count,
        count(*) filter (where evidence_status = 'confirmed_primary') as stack_confirmed_primary_count,
        count(*) filter (where evidence_status = 'partial_primary') as stack_partial_primary_count,
        count(*) filter (where evidence_status = 'indirect_primary') as stack_indirect_primary_count,
        count(*) filter (where evidence_status = 'external_claim') as stack_external_claim_count,
        count(*) filter (where evidence_status = 'inference') as stack_inference_count,
        count(*) filter (where evidence_status = 'unconfirmed') as stack_unconfirmed_count
    from {{ ref('theme_stack_roles') }}
    group by theme_id
),
observables as (
    select
        theme_id,
        count(*) as observable_count,
        count(*) filter (where evidence_status = 'confirmed_primary') as observable_confirmed_primary_count,
        count(*) filter (where evidence_status = 'partial_primary') as observable_partial_primary_count,
        count(*) filter (where evidence_status = 'indirect_primary') as observable_indirect_primary_count,
        count(*) filter (where evidence_status = 'external_claim') as observable_external_claim_count,
        count(*) filter (where evidence_status = 'inference') as observable_inference_count,
        count(*) filter (where evidence_status = 'unconfirmed') as observable_unconfirmed_count,
        count(*) filter (where evidence_status <> 'confirmed_primary') as observable_open_count
    from {{ ref('theme_observables') }}
    group by theme_id
),
falsifiers as (
    select
        theme_id,
        count(*) as falsifier_count,
        count(*) filter (where falsifier_status = 'open') as open_falsifier_count,
        count(*) filter (where falsifier_status = 'triggered') as triggered_falsifier_count
    from {{ ref('theme_falsifiers') }}
    group by theme_id
),
links as (
    select
        theme_id,
        count(*) filter (where target_kind = 'hypothesis') as linked_hypothesis_count,
        count(*) filter (where target_kind = 'constraint_node') as linked_constraint_node_count,
        count(*) filter (where target_kind = 'application') as linked_application_count
    from {{ ref('theme_knowledge_links') }}
    group by theme_id
),
joined as (
    select
        t.theme_id,
        t.rank,
        t.name,
        t.status,
        t.decision_cutoff,
        coalesce(s.stack_role_count, 0) as stack_role_count,
        coalesce(s.beneficiary_role_count, 0) as beneficiary_role_count,
        coalesce(s.payer_role_count, 0) as payer_role_count,
        coalesce(s.substitute_role_count, 0) as substitute_role_count,
        coalesce(s.commoditized_role_count, 0) as commoditized_role_count,
        coalesce(s.stack_confirmed_primary_count, 0) as stack_confirmed_primary_count,
        coalesce(s.stack_partial_primary_count, 0) as stack_partial_primary_count,
        coalesce(s.stack_indirect_primary_count, 0) as stack_indirect_primary_count,
        coalesce(s.stack_external_claim_count, 0) as stack_external_claim_count,
        coalesce(s.stack_inference_count, 0) as stack_inference_count,
        coalesce(s.stack_unconfirmed_count, 0) as stack_unconfirmed_count,
        coalesce(o.observable_count, 0) as observable_count,
        coalesce(o.observable_confirmed_primary_count, 0) as observable_confirmed_primary_count,
        coalesce(o.observable_partial_primary_count, 0) as observable_partial_primary_count,
        coalesce(o.observable_indirect_primary_count, 0) as observable_indirect_primary_count,
        coalesce(o.observable_external_claim_count, 0) as observable_external_claim_count,
        coalesce(o.observable_inference_count, 0) as observable_inference_count,
        coalesce(o.observable_unconfirmed_count, 0) as observable_unconfirmed_count,
        coalesce(o.observable_open_count, 0) as observable_open_count,
        coalesce(f.falsifier_count, 0) as falsifier_count,
        coalesce(f.open_falsifier_count, 0) as open_falsifier_count,
        coalesce(f.triggered_falsifier_count, 0) as triggered_falsifier_count,
        coalesce(l.linked_hypothesis_count, 0) as linked_hypothesis_count,
        coalesce(l.linked_constraint_node_count, 0) as linked_constraint_node_count,
        coalesce(l.linked_application_count, 0) as linked_application_count
    from themes t
    left join stack s using (theme_id)
    left join observables o using (theme_id)
    left join falsifiers f using (theme_id)
    left join links l using (theme_id)
),
graded as (
    select
        *,
        case
            when observable_confirmed_primary_count > 0 or stack_confirmed_primary_count > 0
                then 'primary_present'
            when observable_partial_primary_count + observable_indirect_primary_count
                 + stack_partial_primary_count + stack_indirect_primary_count > 0
                then 'partial_or_indirect_primary_only'
            when observable_external_claim_count + stack_external_claim_count > 0
                then 'external_claim_only'
            else 'unconfirmed_only'
        end as primary_evidence_grade,
        (
            observable_confirmed_primary_count >= 1
            and stack_confirmed_primary_count + stack_partial_primary_count >= 1
        ) as evidence_ready_for_confirmation
    from joined
)
select
    theme_id,
    rank,
    name,
    status,
    decision_cutoff,
    stack_role_count,
    beneficiary_role_count,
    payer_role_count,
    substitute_role_count,
    commoditized_role_count,
    stack_confirmed_primary_count,
    stack_partial_primary_count,
    stack_indirect_primary_count,
    stack_external_claim_count,
    stack_inference_count,
    stack_unconfirmed_count,
    observable_count,
    observable_confirmed_primary_count,
    observable_partial_primary_count,
    observable_indirect_primary_count,
    observable_external_claim_count,
    observable_inference_count,
    observable_unconfirmed_count,
    observable_open_count,
    falsifier_count,
    open_falsifier_count,
    triggered_falsifier_count,
    linked_hypothesis_count,
    linked_constraint_node_count,
    linked_application_count,
    primary_evidence_grade,
    evidence_ready_for_confirmation,
    observable_open_count + (stack_role_count - stack_confirmed_primary_count) as open_evidence_gap_count,
    (
        status = '確認済み'
        and not evidence_ready_for_confirmation
    ) as has_status_evidence_conflict,
    case
        when status = '反証' then 'refuted'
        when status = '終了' then 'closed'
        when status = '確認済み' and evidence_ready_for_confirmation
            then 'confirmed_theme_requires_company_verification'
        else 'theme_hypothesis_live'
    end as readiness
from graded
