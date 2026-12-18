-- A missing transfer row is a failure, not evidence of a successful hold.
select 'robotics-capture' as application_id
from {{ ref('hypothesis_readiness') }}
where application_id = 'robotics-capture'
having count(*) <> 1
    or count(*) filter (where observation_status = 'missing'
        and readiness = 'hold'
        and nullif(trim(confirmed_and_missing), '') is not null
        and nullif(trim(next_document), '') is not null
        and nullif(trim(flip_condition), '') is not null) <> 1
