{{ config(materialized='table') }}

-- Event-sourced facts: known_time controls historical availability; valid_time
-- controls the period the fact describes. Scenario rows stay separate from actuals.
with actual_events as (
    select * replace (cast(known_time as timestamptz) as known_time)
    from {{ ref('evidence_events') }}
    where scenario = 'actual'
),
eligible as (
    select *
    from actual_events
    -- Use the exclusive start of the next UTC day, including fractional seconds.
    where known_time < timestamptz '2026-12-01T00:00:00Z'
),
latest_version as (
    select *, row_number() over (
        partition by logical_event_id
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
          where c.event_type = 'cancellation'
            and c.cancels_event_id = e.event_id
      )
)
select event_id, logical_event_id, source_uri, source_unit, scope,
       cast(valid_time as date) as valid_time,
       known_time, version, value, scenario
from active
where event_type in ('observation', 'correction')
