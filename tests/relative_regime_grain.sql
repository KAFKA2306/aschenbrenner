select question_id, scenario_id
from {{ ref('relative_decision') }}
group by question_id, scenario_id
having count(*) <> 1
