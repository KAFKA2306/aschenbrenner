with inputs as (
    select * from {{ ref('int_market_implied_hurdle') }}
),
schedules as (
    select * from {{ ref('entity_cashflow_schedule') }}
),
discounted as (
    select
        *,
        coalesce(capital_base, equity_value) as effective_capital_base,
        case
            when constraint_node_id is null then coalesce(capture_factor, 1.0)
            else capture_factor
        end as effective_capture_factor,
        case
            when effective_months is null or effective_months < 0
                or discount_bps is null or discount_bps < 0 then null
            when discount_bps = 0 then effective_months / 12.0
            else (1 - power(1 + discount_bps / 10000.0, -effective_months / 12.0)) /
                (12 * (power(1 + discount_bps / 10000.0, 1.0 / 12) - 1))
        end as discounted_years
    from inputs
),
schedule_periods as (
    select
        d.entity_id,
        d.scenario_id,
        d.as_of_date,
        s.period_index,
        case
            when d.effective_months is null or d.effective_months < 0
                or d.discount_bps is null or d.discount_bps < 0
                or s.period_months_end <= s.period_months_start then null
            when s.period_months_start >= d.effective_months then 0.0
            else least(1.0, (d.effective_months - s.period_months_start) * 1.0
                / (s.period_months_end - s.period_months_start))
        end as admitted_fraction,
        case
            when d.discount_bps is null or d.discount_bps < 0 then null
            when d.discount_bps = 0 then 1.0
            else power(1 + d.discount_bps / 10000.0, -s.period_months_end / 12.0)
        end as pv_factor,
        s.operating_excess_cf,
        coalesce(s.growth_capex, 0.0) as growth_capex,
        coalesce(s.net_wc_and_deferred_rev_cf, 0.0) as net_wc_and_deferred_rev_cf,
        coalesce(s.exit_and_maintenance_cost, 0.0) as exit_and_maintenance_cost,
        d.effective_capture_factor
    from discounted d
    join schedules s
        on d.entity_id = s.entity_id
        and d.scenario_id = s.scenario_id
        and cast(d.as_of_date as date) = cast(s.as_of_date as date)
),
schedule_agg as (
    select
        entity_id,
        scenario_id,
        as_of_date,
        count(*) as schedule_period_count,
        sum((operating_excess_cf * effective_capture_factor * admitted_fraction
            - growth_capex * admitted_fraction
            + net_wc_and_deferred_rev_cf * admitted_fraction)
            * pv_factor) as scheduled_excess_pv,
        sum(exit_and_maintenance_cost * pv_factor) as scheduled_exit_cost_pv
    from schedule_periods
    group by entity_id, scenario_id, as_of_date
),
valued as (
    select
        d.*,
        sa.schedule_period_count,
        case
            when sa.schedule_period_count > 0 then sa.scheduled_excess_pv - sa.scheduled_exit_cost_pv
            else d.annual_excess_fcfe * d.effective_capture_factor * d.discounted_years - d.exit_cost_pv
        end as modeled_excess_pv,
        case
            when sa.schedule_period_count > 0 then sa.scheduled_exit_cost_pv
            else d.exit_cost_pv
        end as resolved_exit_cost_pv,
        case
            when sa.schedule_period_count > 0 then sa.scheduled_excess_pv / nullif(d.discounted_years, 0)
            else d.annual_excess_fcfe * d.effective_capture_factor
        end as effective_annual_excess_cf
    from discounted d
    left join schedule_agg sa
        on d.entity_id = sa.entity_id
        and d.scenario_id = sa.scenario_id
        and d.as_of_date = sa.as_of_date
),
with_implied as (
    select
        *,
        case when isfinite(effective_capital_base) and effective_capital_base > 0 then
            (required_excess_pv + resolved_exit_cost_pv) / nullif(discounted_years, 0)
        end as required_annual_excess_fcfe,
        required_excess_pv + resolved_exit_cost_pv as total_hurdle_pv,
        case
            when discount_bps is null or discount_bps <= 0 then null
            else 12.0 * (power(1 + discount_bps / 10000.0, 1.0 / 12.0) - 1.0)
        end as monthly_annuity_rate
    from valued
),
implied_moat as (
    select
        *,
        case
            when total_hurdle_pv is null or not isfinite(total_hurdle_pv)
                or discount_bps is null or discount_bps < 0 then null
            when total_hurdle_pv <= 0 and effective_annual_excess_cf is not null then 0.0
            when effective_annual_excess_cf is null or not isfinite(effective_annual_excess_cf)
                or effective_annual_excess_cf <= 0 then null
            when discount_bps = 0 then 12.0 * total_hurdle_pv / effective_annual_excess_cf
            when (monthly_annuity_rate * total_hurdle_pv / effective_annual_excess_cf) < 1.0 then
                -12.0 * ln(1.0 - (monthly_annuity_rate * total_hurdle_pv / effective_annual_excess_cf))
                / ln(1.0 + discount_bps / 10000.0)
            else null
        end as implied_moat_months,
        case
            when total_hurdle_pv > 0
                and effective_annual_excess_cf > 0
                and discount_bps > 0
                and (monthly_annuity_rate * total_hurdle_pv / effective_annual_excess_cf) >= 1.0
            then true else false
        end as implied_exceeds_perpetuity
    from with_implied
),
normalized as (
    select
        *,
        modeled_excess_pv - required_excess_pv as valuation_gap,
        case when isfinite(effective_capital_base) and effective_capital_base > 0
            then (modeled_excess_pv - required_excess_pv) / effective_capital_base
        end as raw_gap_per_invested_unit
    from implied_moat
)
select
    entity_id,
    scenario_id,
    as_of_date,
    currency,
    discount_bps,
    coalesce(resolved_valuation_basis, 'equity_fcfe') as valuation_basis,
    effective_months,
    implied_moat_months,
    case
        when effective_months is not null and implied_moat_months is not null
        then effective_months - implied_moat_months
    end as moat_surplus_months,
    implied_exceeds_perpetuity,
    required_excess_pv,
    required_annual_excess_fcfe,
    modeled_excess_pv,
    case
        when isfinite(required_excess_pv) and required_excess_pv > 0
            and isfinite(modeled_excess_pv)
        then modeled_excess_pv / required_excess_pv
    end as hurdle_payback_multiple,
    valuation_gap,
    case when isfinite(raw_gap_per_invested_unit) then raw_gap_per_invested_unit end
        as gap_per_invested_unit,
    case when isfinite(raw_gap_per_invested_unit)
        then 'requires_comparison' else 'needs_evidence' end as readiness
from normalized
