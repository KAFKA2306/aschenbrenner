with inputs as (
    select * from {{ ref('int_market_implied_hurdle') }}
), discounted as (
    select
        *,
        case
            when effective_months is null or effective_months < 0
                or discount_bps is null or discount_bps < 0 then null
            when discount_bps = 0 then effective_months / 12.0
            else (1 - power(1 + discount_bps / 10000.0, -effective_months / 12.0)) /
                (12 * (power(1 + discount_bps / 10000.0, 1.0 / 12) - 1))
        end as discounted_years
    from inputs
), valued as (
    select
        *,
        annual_excess_fcfe * discounted_years - exit_cost_pv as modeled_excess_pv,
        case when isfinite(equity_value) and equity_value > 0 then
            (required_excess_pv + exit_cost_pv) / nullif(discounted_years, 0)
        end as required_annual_excess_fcfe
    from discounted
), normalized as (
    select
        *,
        modeled_excess_pv - required_excess_pv as valuation_gap,
        case when isfinite(equity_value) and equity_value > 0
            then (modeled_excess_pv - required_excess_pv) / equity_value
        end as raw_gap_per_invested_unit
    from valued
)
select
    entity_id, scenario_id, as_of_date, currency, discount_bps,
    effective_months, required_excess_pv, required_annual_excess_fcfe, modeled_excess_pv,
    valuation_gap,
    case when isfinite(raw_gap_per_invested_unit) then raw_gap_per_invested_unit end
        as gap_per_invested_unit,
    case when isfinite(raw_gap_per_invested_unit)
        then 'requires_comparison' else 'hold' end as readiness
from normalized
