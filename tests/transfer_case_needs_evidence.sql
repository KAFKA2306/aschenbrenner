-- A missing transfer row is a failure: the case must stay explicitly needs_evidence with all three gaps.
select 'robotics-capture' as application_id
from {{ ref('hypothesis_readiness') }}
where application_id = 'robotics-capture'
having count(*) <> 1
    or count(*) filter (where observation_status = 'missing'
        and readiness = 'needs_evidence'
        and nullif(trim(confirmed_and_missing), '') is not null
        and nullif(trim(next_document), '') is not null
        and nullif(trim(flip_condition), '') is not null) <> 1
