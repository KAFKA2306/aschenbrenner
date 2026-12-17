select
    *,
    equity_value - baseline_equity_pv as required_excess_pv,
    case
        when supply_months is not null and erosion_months is not null
            and contract_months is not null
        then least(supply_months, erosion_months, contract_months)
    end as effective_months
from {{ ref('valuation_inputs') }}
