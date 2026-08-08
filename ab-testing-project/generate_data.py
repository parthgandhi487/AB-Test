"""
Generates synthetic data for an A/B test: "One-Click Checkout" redesign.

Scenario
--------
An e-commerce company tests a redesigned checkout flow (fewer steps,
auto-filled shipping info) against the existing multi-step checkout.

Primary metric   : conversion rate (checkout started -> purchase completed)
Secondary metric : revenue per user
Guardrail metric : refund rate (make sure the new flow isn't causing bad purchases)

The data is generated with:
- A true underlying treatment effect (~+1.8pp conversion lift)
- Segment-level heterogeneity (mobile users benefit more than desktop —
  used later in the notebook to illustrate Simpson's paradox / segment analysis)
- Day-of-week seasonality
- Realistic noise so the effect isn't trivially obvious without a proper test
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

OUT = "/home/claude/ab-testing-project/data"
import os
os.makedirs(OUT, exist_ok=True)

N_USERS = 40000
START_DATE = datetime(2026, 3, 1)
EXPERIMENT_DAYS = 21

# ---------------------------------------------------------------
# Assign users to variant (50/50 randomization)
# ---------------------------------------------------------------
user_ids = np.arange(1, N_USERS + 1)
variant = np.random.choice(["control", "treatment"], size=N_USERS, p=[0.5, 0.5])

device = np.random.choice(["mobile", "desktop"], size=N_USERS, p=[0.62, 0.38])
user_type = np.random.choice(["new", "returning"], size=N_USERS, p=[0.45, 0.55])

# Assign each user a random day they entered the experiment
day_offset = np.random.randint(0, EXPERIMENT_DAYS, size=N_USERS)
entry_date = [START_DATE + timedelta(days=int(d)) for d in day_offset]

# ---------------------------------------------------------------
# Baseline conversion rates by segment (control group)
# ---------------------------------------------------------------
base_rate = {
    ("mobile", "new"): 0.086,
    ("mobile", "returning"): 0.112,
    ("desktop", "new"): 0.104,
    ("desktop", "returning"): 0.135,
}

# Treatment effect (lift) by segment — mobile users benefit more from the
# streamlined flow than desktop users, who already had an easier time.
treatment_lift = {
    "mobile": 0.028,   # +2.8pp on mobile
    "desktop": 0.006,  # +0.6pp on desktop (much smaller)
}

# Day-of-week multiplier (weekend browsing, weekday buying — mild effect)
dow_multiplier = {0: 1.00, 1: 1.03, 2: 1.05, 3: 1.04, 4: 0.98, 5: 0.85, 6: 0.88}

rows = []
for i in range(N_USERS):
    uid = user_ids[i]
    v = variant[i]
    dev = device[i]
    utype = user_type[i]
    edate = entry_date[i]
    dow = edate.weekday()

    p_convert = base_rate[(dev, utype)] * dow_multiplier[dow]
    if v == "treatment":
        p_convert += treatment_lift[dev]

    p_convert = min(max(p_convert, 0.01), 0.95)
    converted = np.random.binomial(1, p_convert)

    # Revenue: only purchasers generate revenue; log-normal spend distribution
    if converted:
        base_spend = 68 if utype == "new" else 82
        # Treatment slightly nudges average order value up too (better UX -> less cart abandonment on upsells)
        spend_mult = 1.04 if v == "treatment" else 1.0
        revenue = float(np.random.lognormal(mean=np.log(base_spend * spend_mult), sigma=0.45))
        revenue = round(revenue, 2)

        # Refund guardrail: treatment should NOT increase refund rate.
        # Small baseline refund rate, no meaningful difference by design.
        refund_prob = 0.045 if v == "treatment" else 0.047
        refunded = np.random.binomial(1, refund_prob)
    else:
        revenue = 0.0
        refunded = 0

    rows.append({
        "user_id": uid,
        "variant": v,
        "device": dev,
        "user_type": utype,
        "entry_date": edate.date(),
        "converted": converted,
        "revenue": revenue,
        "refunded": refunded,
    })

df = pd.DataFrame(rows)
df.to_csv(f"{OUT}/ab_test_results.csv", index=False)

print(f"Generated {len(df):,} rows")
print(df.groupby("variant")["converted"].mean())
print("\nSample ratio check:")
print(df["variant"].value_counts())
