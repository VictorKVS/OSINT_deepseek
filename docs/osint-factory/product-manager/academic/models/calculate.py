"""OSF-PM-MODEL-001 — reproducible scenario calculations; no external API.
PM-09..13; input CSVs are author assumptions, not measured market data.
Run with Python 3 standard library. No data are modified.
"""
import csv
import math
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=";"))

def main():
    labor = defaultdict(float)
    hours = defaultdict(float)
    for row in read("wbs.csv"):
        a, m, b = [float(row[k]) for k in ("a_hours", "m_hours", "b_hours")]
        assert 0 < a <= m <= b
        h = (a + 4*m + b)/6
        hours[row["stage"]] += h
        labor[row["stage"]] += h*float(row["rate_rub_per_hour"])
    direct = {"M1": 30000, "M2": 60000}
    investment = sum((labor[k]+direct[k])*1.15 for k in direct)
    assert math.isclose(investment, 2263621.6666666665, abs_tol=.01)
    assert math.isclose(sum(hours.values()), 951, abs_tol=.01)
    print("Investment", round(investment, 2), "hours", sum(hours.values()))
    expected = {(r["scenario"], int(r["month"])): r
                for r in read("monthly-cashflow.csv")}
    assert len(expected) == 108
    by_scenario = defaultdict(list)
    for row in read("scenarios.csv"):
        by_scenario[row["scenario"]].append(row)
    checks = 0
    base_active = []
    for scenario, inputs in by_scenario.items():
        inputs.sort(key=lambda r: int(r["month"]))
        assert [int(r["month"]) for r in inputs] == list(range(1,13))
        active = 0
        cum = npv = -investment
        payback = None
        rev12 = opex12 = 0
        for t in range(1, 37):
            row = inputs[min(t-1,11)]
            P, V, F = [int(row[k]) for k in ("price_rub", "variable_rub", "fixed_rub")]
            new = int(row["new_subscriptions"]) if t <= 12 else 0
            churn = int(row["churned_subscriptions"]) if t <= 12 else 0
            active += new - churn
            assert active >= 0 and P > V >= 0
            rev = P*active
            opex = F+V*active
            cf = rev-opex
            cum += cf
            discounted = cf/(1.20**(t/12))
            npv += discounted
            if payback is None and cum >= 0:
                payback = t
            if t <= 12:
                rev12 += rev
                opex12 += opex
            if scenario == "base":
                base_active.append(active)
            actual = expected[(scenario,t)]
            for key, value in {
                "new":new, "churn":churn, "active":active, "revenue_rub":rev,
                "opex_rub":opex, "cashflow_proxy_rub":cf,
                "cumulative_after_investment_rub":cum, "discounted_cf_rub":discounted
            }.items():
                assert abs(float(actual[key])-value) <= .011, (scenario,t,key)
                checks += 1
        print(scenario, "active12", active, "BE", math.ceil(F/(P-V)),
              "revenue12", rev12, "opex12", opex12,
              "payback", payback, "NPV", round(npv,2), "ROI", round(cum/investment,4))
    for label,P,V,F,I,rate in [
        ("base",7000,2000,80000,investment,.2),
        ("price-10%",6300,2000,80000,investment,.2),
        ("variable+40%",7000,2800,80000,investment,.2),
        ("fixed+25%",7000,2000,100000,investment,.2),
        ("investment+20%",7000,2000,80000,investment*1.2,.2),
        ("discount30%",7000,2000,80000,investment,.3),
    ]:
        cum = npv = -I
        payback = None
        for t,n in enumerate(base_active,1):
            cf = n*(P-V)-F
            cum += cf
            npv += cf/(1+rate)**(t/12)
            if payback is None and cum >= 0:
                payback = t
        print(label, round(npv), payback)
    assert checks == 864
    assert sum([1537200,366000,922320,300000,410750,462000,2160000,684000,867000,1531565]) == 9240835
    assert (684000+867000)/2 == 775500
    assert math.isclose(sum([215000,206500,170000,155000,225000,165000])/6,189416.66666666666)
    print("PASS:", checks, "monthly field comparisons; WBS, procurement and salary arithmetic")

if __name__ == "__main__":
    main()
