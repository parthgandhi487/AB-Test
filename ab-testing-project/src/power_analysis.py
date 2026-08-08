"""
Pre-experiment power analysis for the checkout A/B test.

Answers: "How many users do we need per variant to reliably detect the
effect we care about?" — the step most portfolio A/B projects skip, but
the one a data scientist is actually expected to do *before* launching
a test.
"""

import numpy as np
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize


def required_sample_size(
    baseline_rate: float,
    mde_abs: float,
    alpha: float = 0.05,
    power: float = 0.80,
) -> int:
    """
    Calculate required sample size per variant for a two-proportion test.

    Parameters
    ----------
    baseline_rate : current (control) conversion rate, e.g. 0.11
    mde_abs       : minimum detectable effect, absolute, e.g. 0.01 for +1pp
    alpha         : significance level (Type I error tolerance)
    power         : desired statistical power (1 - Type II error rate)
    """
    treatment_rate = baseline_rate + mde_abs
    effect_size = proportion_effectsize(treatment_rate, baseline_rate)

    analysis = NormalIndPower()
    n_per_group = analysis.solve_power(
        effect_size=effect_size, alpha=alpha, power=power, ratio=1.0, alternative="two-sided"
    )
    return int(np.ceil(n_per_group))


def days_to_reach_sample_size(n_per_group: int, daily_users_per_group: int) -> int:
    """Rough runtime estimate given expected daily traffic per variant."""
    return int(np.ceil(n_per_group / daily_users_per_group))


if __name__ == "__main__":
    baseline = 0.11          # ~11% current checkout conversion rate
    mde = 0.01                # want to detect at least a +1pp absolute lift

    n = required_sample_size(baseline_rate=baseline, mde_abs=mde)
    print(f"Baseline conversion rate: {baseline:.1%}")
    print(f"Minimum detectable effect: +{mde:.1%} absolute")
    print(f"Required sample size per variant: {n:,}")
    print(f"Total sample size needed: {n * 2:,}")

    daily_traffic = 1200  # example: ~1,200 checkout-starters per variant per day
    days = days_to_reach_sample_size(n, daily_traffic)
    print(f"\nAt ~{daily_traffic:,} users/day per variant, "
          f"the test needs to run for approximately {days} days.")
