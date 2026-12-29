#!/usr/bin/env python3
"""Deterministic valuation arithmetic checks; no model calls."""
import argparse
import json
import math
import sys


def positive(name, value):
    if value < 0 or not math.isfinite(value):
        raise ValueError(f"{name} must be finite and nonnegative")


def calculate(a):
    if a.mode == "gordon":
        y, g = a.cash_yield, a.perpetual_growth
        if y < 0 or g < 0 or not math.isfinite(y) or not math.isfinite(g) or y <= g:
            raise ValueError("cash_yield and perpetual_growth must be nonnegative and cash_yield > perpetual_growth")
        positive("target_value", a.target_value)
        fcf = a.target_value * (y - g)
        revenue = a.revenue if a.revenue is not None else (a.target_value / a.multiple if a.multiple else None)
        margin = fcf / revenue if revenue not in (None, 0) else None
        return {"mode":"gordon", "currency":"USD", "period":"annual", "target_value":a.target_value,
                "cash_yield":y, "perpetual_growth":g, "required_annual_fcf":fcf,
                "revenue":revenue, "multiple":a.multiple, "required_revenue":a.target_value/a.multiple if a.multiple else None,
                "required_fcf_margin":margin, "fcf_to_revenue_ratio":margin}
    if any(v is None for v in (a.equity_value,a.effective_months,a.discount_bps)) or a.effective_months == 0:
        return {"mode":"window", "status":"needs_evidence", "equity_value":a.equity_value,
                "effective_months":a.effective_months,"discount_bps":a.discount_bps,"discounted_years":None}
    for name, value in (("equity_value",a.equity_value),("effective_months",a.effective_months),("discount_bps",a.discount_bps)):
        positive(name,value)
    r, months = a.discount_bps/10000.0, a.effective_months
    years = months/12.0 if r == 0 else (1-(1+r)**(-months/12))/(12*((1+r)**(1/12)-1))
    return {"mode":"window","status":"ready","equity_value":a.equity_value,"effective_months":months,"discount_bps":a.discount_bps,"discounted_years":years}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("gordon","window"),nargs="?",default="gordon")
    p.add_argument("--target-value",type=float,default=0.0); p.add_argument("--cash-yield",type=float,default=.10)
    p.add_argument("--perpetual-growth",type=float,default=.03); p.add_argument("--revenue",type=float)
    p.add_argument("--multiple",type=float); p.add_argument("--equity-value",type=float)
    p.add_argument("--effective-months",type=float); p.add_argument("--discount-bps",type=float)
    try:
        a=p.parse_args();
        if a.multiple is not None and (a.multiple <= 0 or not math.isfinite(a.multiple)): raise ValueError("multiple must be finite and positive")
        if a.revenue is not None: positive("revenue",a.revenue)
        print(json.dumps(calculate(a),sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False))
    except ValueError as e:
        print(str(e),file=sys.stderr); return 2
    return 0

if __name__ == "__main__": raise SystemExit(main())
