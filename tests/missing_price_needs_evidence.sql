select m.question_id
from {{ ref('comparison_readiness') }} m
join {{ ref('comparison_inputs') }} i using (question_id)
where (i.subject_price is null or i.alternative_price is null)
  and m.readiness <> 'needs_evidence'
