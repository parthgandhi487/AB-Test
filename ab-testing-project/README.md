# A/B Test Analysis: One-Click Checkout Redesign

An end-to-end A/B testing project — from pre-experiment power analysis
through hypothesis testing, guardrail checks, and segment-level analysis —
built to show the full statistical workflow a data analyst/scientist is
expected to run, not just a `p < 0.05` headline.

## Experiment Overview

An e-commerce company tests a redesigned one-click checkout flow
(auto-filled shipping/payment) against the existing multi-step checkout.

| | |
|---|---|
| **Primary metric** | Conversion rate (checkout started → purchase completed) |
| **Secondary metric** | Revenue per user |
| **Guardrail metric** | Refund rate |
| **Randomization unit** | User (50/50 split) |
| **Sample size** | ~40,000 users over 21 days |

## Why This Project Is Different From a Typical "A/B Test" Portfolio Piece

Most A/B testing portfolio projects jump straight to a t-test on a toy
dataset. This one includes the parts that actually matter in practice:

1. **Pre-experiment power analysis** — calculating required sample size
   *before* looking at results, based on a defined minimum detectable effect (MDE)
2. **Sample Ratio Mismatch (SRM) check** — validating the randomization
   actually worked before trusting anything downstream
3. **Guardrail metrics** — checking the change didn't break something else
   (refund rate), framed as a non-inferiority test, not just "did it improve"
4. **Segment-level analysis** — the pooled effect can hide very different
   underlying stories (here, mobile users benefit far more than desktop —
   the same logic behind Simpson's paradox)
5. **A note on peeking/sequential testing** — why checking significance daily
   and stopping early inflates false positives, and how to guard against it

## Project Structure
```
├── requirements.txt
├── data/
│   └── ab_test_results.csv       # 40,000 users: variant, device, user_type, converted, revenue, refunded
├── notebooks/
│   └── ab_test_analysis.ipynb    # Full analysis (pre-executed, with charts)
└── src/
    ├── power_analysis.py         # Sample size / MDE calculations
    └── stats_tests.py            # SRM check, two-proportion z-test, Welch's t-test, guardrail check
```

## Setup

```bash
pip install -r requirements.txt
jupyter notebook notebooks/ab_test_analysis.ipynb
```

## Methods Used
- **Power analysis**: `statsmodels.stats.power.NormalIndPower` to calculate
  required sample size for a two-proportion test given a target MDE
- **SRM check**: chi-square goodness-of-fit test on the observed vs.
  expected variant split
- **Primary metric test**: two-proportion z-test (`statsmodels.stats.proportion.proportions_ztest`)
  with a 95% confidence interval on the absolute lift
- **Secondary metric test**: Welch's t-test (unequal variances) on
  revenue-per-user, including non-converters as $0
- **Guardrail check**: two-proportion z-test framed as a non-inferiority
  check on refund rate
- **Segment analysis**: the same conversion test re-run within
  device × user-type segments to check for effect heterogeneity

## Results Summary

| Metric | Control | Treatment | Change | Significant? |
|---|---|---|---|---|
| Conversion rate | ~10.7% | ~12.6% | **+1.9pp (+18% relative)** | ✅ Yes (p < 0.001) |
| Revenue per user | ~$9.07 | ~$11.09 | **+$2.01 (+22% relative)** | ✅ Yes (p < 0.001) |
| Refund rate (guardrail) | ~4.6% | ~4.1% | -0.5pp (not worse) | ✅ Passes |

**Recommendation:** Ship the redesign. The effect is statistically
significant, exceeds the pre-registered minimum detectable effect, is
corroborated by the revenue metric, and doesn't trip the guardrail. The lift
is concentrated in mobile users — worth knowing if a phased rollout is
preferred over a full launch.

## Data
Synthetic data generated with a known underlying treatment effect (see
`generate_data.py` if included, or regenerate similarly) — built this way so
the "correct" statistical conclusion is known in advance, which is useful
for validating that the testing code is actually working correctly rather
than just producing plausible-looking numbers.

## Possible Extensions
- Add a Bayesian A/B testing approach (e.g. Beta-Binomial model) alongside
  the frequentist tests for comparison
- Implement a sequential testing method (alpha-spending) to allow valid
  early stopping
- Extend guardrails to page load time / error rate if instrumentation data were available
