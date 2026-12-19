select entity_id
from {{ ref('valuation_gap') }}
where readiness <> 'needs_evidence'
  and gap_per_invested_unit is null
