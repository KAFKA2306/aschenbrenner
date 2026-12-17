{{ config(materialized='table') }}

-- Event-sourced facts: known_time controls historical availability; valid_time
-- controls the period the fact describes. Scenario rows stay separate from actuals.
with eligible as (
    select *
    from {{ ref('evidence_events') }}
    where cast(known_time as timestamp) <= cast('2026-11-30T23:59:59Z' as timestamptz)
      and scenario = 'actual'
),
latest_version as (
    select *, row_number() over (
        partition by logical_event_id
        order by version desc, cast(known_time as timestamp) desc, event_id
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
       cast(known_time as timestamptz) as known_time,
       version, value, scenario
from active
where event_type in ('observation', 'correction')
