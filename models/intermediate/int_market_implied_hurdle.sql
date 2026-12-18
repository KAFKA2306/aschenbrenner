with inputs as (
    select * from {{ ref('valuation_inputs') }}
),
regimes as (
    select * from {{ ref('ai_scaling_regimes') }}
),
dynamics as (
    select * from {{ ref('int_constraint_supply_dynamics') }}
),
exposures as (
    select * from {{ ref('entity_constraints') }}
),
resolved as (
    select
        v.*,
        coalesce(v.valuation_basis, 'equity_fcfe') as resolved_valuation_basis,
        case
            when coalesce(v.valuation_basis, 'equity_fcfe') = 'ev_fcff' then v.enterprise_value
            when coalesce(v.valuation_basis, 'equity_fcfe') = 'equity_fcfe' then v.equity_value
        end as capital_base,
        case
            when coalesce(v.valuation_basis, 'equity_fcfe') = 'ev_fcff' then v.baseline_ev_pv
            when coalesce(v.valuation_basis, 'equity_fcfe') = 'equity_fcfe' then v.baseline_equity_pv
        end as baseline_base,
        ec.role as constraint_role,
        ec.pricing_mechanism,
        ec.capture_share,
        ec.contract_cap_months,
        case
            when v.constraint_node_id is null then 1.0
            when ec.role = 'payer' then 0.0
            when ec.pricing_mechanism = 'fixed_price' then 0.0
            when ec.pricing_mechanism = 'market_spot' then coalesce(ec.capture_share, 1.0)
            when ec.pricing_mechanism in ('capped_range', 'cost_plus') then ec.capture_share
        end as capture_factor,
        d.derived_supply_months,
        coalesce(
            least(d.derived_supply_months, v.supply_months),
            d.derived_supply_months,
            v.supply_months
        ) as effective_supply_months,
        case
            when v.erosion_months is null then null
            when r.ai_design_erosion_multiplier is not null and r.ai_design_erosion_multiplier > 0
                then cast(floor(v.erosion_months / r.ai_design_erosion_multiplier) as integer)
            else v.erosion_months
        end as effective_erosion_months,
        coalesce(
            least(v.contract_months, ec.contract_cap_months),
            v.contract_months,
            ec.contract_cap_months
        ) as effective_contract_months
    from inputs v
    left join regimes r
        on v.scenario_id = r.scenario_id
    left join exposures ec
        on v.entity_id = ec.entity_id
        and v.constraint_node_id = ec.constraint_node_id
    left join dynamics d
        on v.constraint_node_id = d.constraint_node_id
        and v.scenario_id = d.scenario_id
        and v.as_of_date = d.as_of_date
)
select
    *,
    capital_base - baseline_base as required_excess_pv,
    case
        when effective_supply_months is not null
            and effective_erosion_months is not null
            and effective_contract_months is not null
        then least(effective_supply_months, effective_erosion_months, effective_contract_months)
    end as effective_months
from resolved
