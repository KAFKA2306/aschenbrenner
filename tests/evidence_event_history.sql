-- At the cutoff, the correction is current, the cancelled logical event is absent,
-- and counterfactual input never contaminates observed actuals.
select 'correction' as failure
where (select count(*) from {{ ref('int_evidence_events_as_of') }}
       where logical_event_id = 'memory-price-2026-10' and value = 8) <> 1
union all
select 'cancellation'
where exists (select 1 from {{ ref('int_evidence_events_as_of') }}
              where logical_event_id = 'memory-price-2026-11')
union all
select 'scenario isolation'
where exists (select 1 from {{ ref('int_evidence_events_as_of') }} where scenario <> 'actual')
union all
select 'source and unit required'
where exists (select 1 from {{ ref('int_evidence_events_as_of') }}
              where source_uri is null or source_unit is null or scope is null)
union all
select 'offset before cutoff retained'
where not exists (select 1 from {{ ref('int_evidence_events_as_of') }}
                  where logical_event_id = 'offset-before-cutoff')
union all
select 'offset after cutoff excluded'
where exists (select 1 from {{ ref('int_evidence_events_as_of') }}
              where logical_event_id = 'offset-after-cutoff')
