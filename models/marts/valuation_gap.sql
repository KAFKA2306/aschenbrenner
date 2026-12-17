with inputs as (
    select * from {{ ref('int_market_implied_hurdle') }}
), valued as (
    select
        *,
        case
            when effective_months is null or annual_excess_fcfe is null
                or exit_cost_pv is null or discount_bps is null
                or discount_bps < 0 or effective_months < 0 then null
            when discount_bps = 0 then annual_excess_fcfe * effective_months / 12.0 - exit_cost_pv
            else annual_excess_fcfe / 12.0 *
                (1 - power(1 + discount_bps / 10000.0, -effective_months / 12.0)) /
                (power(1 + discount_bps / 10000.0, 1.0 / 12) - 1) - exit_cost_pv
        end as modeled_excess_pv
    from inputs
)
select
    entity_id, scenario_id, as_of_date, currency, discount_bps,
    effective_months, required_excess_pv, modeled_excess_pv,
    modeled_excess_pv - required_excess_pv as valuation_gap,
    (modeled_excess_pv - required_excess_pv) / nullif(equity_value, 0) as gap_per_invested_unit,
    case when modeled_excess_pv is null or required_excess_pv is null
        or equity_value is null or equity_value <= 0
        then 'hold' else 'requires_comparison' end as readiness
from valued
