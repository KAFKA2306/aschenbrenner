-- A comparison must return one row for each of the three regimes, even when inputs need evidence.
select c.question_id
from {{ ref('comparison_readiness') }} c
left join {{ ref('relative_decision') }} d using (question_id)
group by c.question_id
having count(d.question_id) <> 3 or count(distinct d.scenario_id) <> 3
