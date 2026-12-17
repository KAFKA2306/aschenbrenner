select entity_id
from {{ ref('valuation_gap') }}
where readiness <> 'hold'
  and gap_per_invested_unit is null
