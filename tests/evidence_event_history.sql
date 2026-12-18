-- Production evidence_events must only contain real HTTPS primary sources,
-- never test fixtures, and background polarity must never act as supporting evidence.
select 'fixture uri in seeds' as failure
from {{ ref('evidence_events') }}
where source_uri is null or source_uri not like 'https://%'
union all
select 'scenario isolation'
from {{ ref('int_evidence_events_as_of') }}
where scenario <> 'actual'
union all
select 'background treated as support'
from {{ ref('int_evidence_events_as_of') }}
where polarity = 'background' and is_supporting_evidence
union all
select 'source and unit required'
from {{ ref('int_evidence_events_as_of') }}
where source_uri is null or source_unit is null or scope is null
union all
select 'duplicate logical event per question'
from (
    select question_id, logical_event_id
    from {{ ref('int_evidence_events_as_of') }}
    group by question_id, logical_event_id
    having count(*) <> 1
)
