"""OSF-PM-MODEL-002: compare historical base with B1/B2, 36 months.
Sources: PM-07 v1.1, PM-09, PM-10 v1.1, PM-11 and scenarios.csv.
All assumptions, no real sales/financial forecast. No file writes or network.
"""
import csv
import math
from pathlib import Path

I = 2263621.6666666665  # historical PM-09 WBS; includes economic labor
RATE = 0.20             # scenario, not WACC


def seats(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = sorted((r for r in csv.DictReader(f, delimiter=";")
                       if r["scenario"] == "base"), key=lambda r: int(r["month"]))
    assert [int(r["month"]) for r in rows] == list(range(1, 13))
    n, curve = 0, []
    for r in rows:
        n += int(r["new_subscriptions"]) - int(r["churned_subscriptions"])
        assert n >= 0
        curve.append(n)
    return curve + [n] * 24


def variable(minutes, acceptance):
    if not 0 < acceptance <= 1 or minutes < 0:
        raise ValueError("Invalid acceptance or time")
    return 10 * (175 + 1200 * minutes / 60) / acceptance + 250


def evaluate(curve, price, var, fixed, investment=I, annual=RATE):
    cum = npv = -investment
    peak, peak_month = investment, 0
    payback = None
    revenue12 = opex12 = 0
    for t, n in enumerate(curve, 1):
        revenue = n * price
        expense = fixed + n * var
        cf = revenue - expense
        cum += cf
        npv += cf / (1 + annual) ** (t / 12)
        if -cum > peak:
            peak, peak_month = -cum, t
        if payback is None and cum >= 0:
            payback = t
        if t <= 12:
            revenue12 += revenue
            opex12 += expense
    return dict(revenue12=revenue12, opex12=opex12, result12=revenue12-opex12,
                result_m12=curve[11]*(price-var)-fixed, peak=peak,
                peak_month=peak_month, payback=payback, npv=npv, roi=cum/investment,
                cumulative36=cum, be=math.ceil(fixed/(price-var)) if price > var else None)


def calculate(curve):
    b1, b2, slow = variable(15, .9), variable(5, .95), variable(10, .9)
    fewer = [math.floor(n * .75) for n in curve]
    cases = {
        "legacy": (curve, 7000, 2000, 80000),
        "B1": (curve, 7000, b1, 80000),
        "B2": (curve, 7000, b2, 80000),
        "B2_price_minus_10pct": (curve, 6300, b2, 80000),
        "B2_seats_minus_25pct": (fewer, 7000, b2, 80000),
        "B2_QA_10min_accept_90pct": (curve, 7000, slow, 80000),
        "B2_fixed_plus_25pct": (curve, 7000, b2, 100000),
        "joint_stress": (fewer, 6300, slow, 100000),
    }
    out = {k:evaluate(*args) for k,args in cases.items()}
    pv_seats = sum(n/(1+RATE)**(t/12) for t,n in enumerate(curve, 1))
    price_threshold = 7000 - out["B2"]["npv"]/pv_seats
    variable_threshold = b2 + out["B2"]["npv"]/pv_seats
    return out, price_threshold, variable_threshold


def main():
    curve = seats(Path(__file__).with_name("scenarios.csv"))
    out, p, v = calculate(curve)
    expected = {"legacy": (179585, 27), "B1": (-3097509, None),
                "B2": (-883807, None), "joint_stress": (-3725085, None)}
    for k, (npv, pay) in expected.items():
        assert round(out[k]["npv"]) == npv and out[k]["payback"] == pay
    assert curve[11] == 42 and out["B2"]["be"] == 21
    assert round(out["B2"]["peak"]) == 2496885 and round(p) == 7951
    assert abs(evaluate(curve,p,variable(5,.95),80000)["npv"]) < .01
    assert abs(evaluate(curve,7000,v,80000)["npv"]) < .01
    for k, res in out.items():
        print(k, {key:round(value,2) if isinstance(value,float) else value
                  for key,value in res.items()})
    print("B2 NPV=0 price/variable thresholds", round(p,2), round(v,2))
    print("PASS: 4 scenario pairs + 6 threshold/control checks")


if __name__ == "__main__":
    main()
