with applications as (
    select * from {{ ref('hypothesis_applications') }}
),
hypotheses as (
    select * from {{ ref('causal_hypotheses') }}
),
defeater_agg as (
    select
        application_id,
        bool_or(defeater_status = 'triggered_refuted') as has_triggered_defeater,
        count(*) filter (where defeater_status = 'open') as open_defeaters
    from {{ ref('defeaters') }}
    group by application_id
),
refuting_events as (
    select
        hypothesis_id,
        bool_or(is_refuting_evidence) as has_refuting_event
    from {{ ref('int_evidence_events_as_of') }}
    group by hypothesis_id
)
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
    coalesce(d.open_defeaters, 0) as open_defeaters,
    coalesce(d.has_triggered_defeater, false) or coalesce(re.has_refuting_event, false) as is_refuted,
    case
        when coalesce(d.has_triggered_defeater, false) or coalesce(re.has_refuting_event, false)
            then 'refuted'
        when a.observation_status = 'available' then 'requires_evaluation'
        else 'needs_evidence'
    end as readiness
from applications a
join hypotheses h using (hypothesis_id)
left join defeater_agg d using (application_id)
left join refuting_events re
    on a.hypothesis_id = re.hypothesis_id
