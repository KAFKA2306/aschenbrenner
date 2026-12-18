-- Axes 1-3: translate AI scaling regimes into physical unit demand,
-- qualified supply ramp after lead times, and endogenous price-supply feedback.
with regimes as (
    select * from {{ ref('ai_scaling_regimes') }}
),
nodes as (
    select * from {{ ref('constraint_nodes') }}
),
econ as (
    select * from {{ ref('constraint_node_economics') }}
),
computed as (
    select
        e.constraint_node_id,
        n.hypothesis_id,
        r.scenario_id,
        e.as_of_date,
        e.unit,
        r.compute_oom_per_year,
        r.inference_rl_share,
        r.demand_growth_multiplier,
        r.ai_design_erosion_multiplier,
        e.expansion_lead_months,
        e.price_response_elasticity,
        e.baseline_ai_demand_units * e.demand_intensity_per_ai_unit * r.demand_growth_multiplier
            as projected_demand,
        e.current_qualified_capacity,
        e.planned_quarterly_addition * (1.0 + coalesce(e.price_response_elasticity, 0.0))
            as effective_quarterly_addition
    from econ e
    join nodes n using (constraint_node_id)
    cross join regimes r
),
balance as (
    select
        *,
        projected_demand - current_qualified_capacity as initial_deficit,
        case
            when projected_demand is null or current_qualified_capacity is null
                or expansion_lead_months is null or expansion_lead_months < 0
                then null
            when projected_demand <= current_qualified_capacity then 0.0
            when effective_quarterly_addition is null or effective_quarterly_addition <= 0 then null
            else ceil(((projected_demand - current_qualified_capacity) / effective_quarterly_addition) * 3.0)
        end as months_to_close_after_lead
    from computed
)
select
    *,
    case
        when expansion_lead_months is null or expansion_lead_months < 0
            or months_to_close_after_lead is null then null
        else cast(expansion_lead_months + months_to_close_after_lead as integer)
    end as derived_supply_months
from balance
