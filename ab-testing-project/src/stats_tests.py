"""
Core statistical tests for A/B test analysis.
"""

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest, proportion_confint


def sample_ratio_mismatch_check(n_control: int, n_treatment: int, expected_ratio: float = 0.5):
    """
    Chi-square goodness-of-fit test to check if the observed split between
    variants matches the expected randomization ratio. A significant result
    (p < 0.01, using a conservative threshold since SRM checks are sensitive)
    suggests a bug in the randomization/logging pipeline — and means the
    experiment results below shouldn't be trusted until it's fixed.
    """
    total = n_control + n_treatment
    expected_control = total * expected_ratio
    expected_treatment = total * (1 - expected_ratio)

    chi2, p_value = stats.chisquare(
        f_obs=[n_control, n_treatment],
        f_exp=[expected_control, expected_treatment],
    )
    return {
        "n_control": n_control,
        "n_treatment": n_treatment,
        "chi2_stat": chi2,
        "p_value": p_value,
        "srm_detected": p_value < 0.01,
    }


def conversion_rate_test(conversions_control, n_control, conversions_treatment, n_treatment, alpha=0.05):
    """
    Two-proportion z-test for the primary conversion metric, with a 95% CI
    on the absolute difference in conversion rates.
    """
    count = np.array([conversions_treatment, conversions_control])
    nobs = np.array([n_treatment, n_control])

    z_stat, p_value = proportions_ztest(count, nobs, alternative="two-sided")

    rate_control = conversions_control / n_control
    rate_treatment = conversions_treatment / n_treatment
    abs_diff = rate_treatment - rate_control
    rel_diff = abs_diff / rate_control

    # Wald CI on the difference in proportions
    se_diff = np.sqrt(
        rate_control * (1 - rate_control) / n_control
        + rate_treatment * (1 - rate_treatment) / n_treatment
    )
    z_crit = stats.norm.ppf(1 - alpha / 2)
    ci_low = abs_diff - z_crit * se_diff
    ci_high = abs_diff + z_crit * se_diff

    return {
        "rate_control": rate_control,
        "rate_treatment": rate_treatment,
        "absolute_lift": abs_diff,
        "relative_lift_pct": rel_diff * 100,
        "z_stat": z_stat,
        "p_value": p_value,
        "ci_95_low": ci_low,
        "ci_95_high": ci_high,
        "significant": p_value < alpha,
    }


def revenue_ttest(revenue_control: pd.Series, revenue_treatment: pd.Series, alpha=0.05):
    """
    Welch's t-test (does not assume equal variances) for revenue-per-user,
    the secondary metric. Uses all users in each variant (including
    non-converters, who contribute $0), so this measures revenue per
    *visitor*, not just per purchaser.
    """
    t_stat, p_value = stats.ttest_ind(revenue_treatment, revenue_control, equal_var=False)

    mean_control = revenue_control.mean()
    mean_treatment = revenue_treatment.mean()
    diff = mean_treatment - mean_control

    se_diff = np.sqrt(
        revenue_control.var(ddof=1) / len(revenue_control)
        + revenue_treatment.var(ddof=1) / len(revenue_treatment)
    )
    z_crit = stats.norm.ppf(1 - alpha / 2)
    ci_low = diff - z_crit * se_diff
    ci_high = diff + z_crit * se_diff

    return {
        "mean_revenue_control": mean_control,
        "mean_revenue_treatment": mean_treatment,
        "absolute_diff": diff,
        "relative_diff_pct": (diff / mean_control) * 100,
        "t_stat": t_stat,
        "p_value": p_value,
        "ci_95_low": ci_low,
        "ci_95_high": ci_high,
        "significant": p_value < alpha,
    }


def guardrail_check(refunds_control, n_purchases_control, refunds_treatment, n_purchases_treatment, alpha=0.05):
    """
    Two-proportion z-test for a guardrail metric (refund rate). Framed as a
    non-inferiority check: we want to confirm treatment did NOT make this
    worse, not just look for statistical significance in either direction.
    """
    count = np.array([refunds_treatment, refunds_control])
    nobs = np.array([n_purchases_treatment, n_purchases_control])
    z_stat, p_value = proportions_ztest(count, nobs, alternative="two-sided")

    rate_control = refunds_control / n_purchases_control
    rate_treatment = refunds_treatment / n_purchases_treatment

    return {
        "refund_rate_control": rate_control,
        "refund_rate_treatment": rate_treatment,
        "absolute_diff": rate_treatment - rate_control,
        "p_value": p_value,
        "flag_regression": (rate_treatment > rate_control) and (p_value < alpha),
    }
