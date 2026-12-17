-- Symbotic's disclosed system counts and consolidated cash flow do not establish
-- comparable site labor or post-acceptance cash economics.
select application_id
from {{ ref('hypothesis_readiness') }}
where application_id = 'robotics-capture'
  and (observation_status <> 'missing' or readiness <> 'hold'
       or confirmed_and_missing is null or next_document is null or flip_condition is null)
