{{ config(materialized='table') }}

-- Event-sourced facts: known_time controls historical availability relative to
-- each question's information_cutoff; polarity separates support/refute from background.
with question_cutoffs as (
    select
        question_id,
        ((cast(information_cutoff as date) + interval '1 day')::timestamp at time zone 'UTC') as cutoff_exclusive_utc
    from {{ ref('comparison_inputs') }}
),
actual_events as (
    select * replace (cast(known_time as timestamptz) as known_time)
    from {{ ref('evidence_events') }}
    where scenario = 'actual'
),
eligible as (
    select e.*, c.cutoff_exclusive_utc
    from actual_events e
    join question_cutoffs c using (question_id)
    where e.known_time < c.cutoff_exclusive_utc
),
latest_version as (
    select *, row_number() over (
        partition by question_id, logical_event_id
        order by version desc, known_time desc, event_id
    ) as version_rank
    from eligible
),
active as (
    select e.*
    from latest_version e
    where version_rank = 1
      and event_type <> 'cancellation'
      and not exists (
          select 1 from eligible c
          where c.question_id = e.question_id
            and c.event_type = 'cancellation'
            and c.cancels_event_id = e.event_id
      )
)
select
    event_id,
    question_id,
    hypothesis_id,
    entity_id,
    logical_event_id,
    polarity,
    polarity = 'refute' as is_refuting_evidence,
    polarity in ('support', 'extend') as is_supporting_evidence,
    source_uri,
    source_unit,
    scope,
    cast(valid_time as date) as valid_time,
    known_time,
    version,
    value,
    scenario
from active
where event_type in ('observation', 'correction')
