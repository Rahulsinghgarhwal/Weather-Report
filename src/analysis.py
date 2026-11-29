"""Numerical analysis: anomalies, trends and extreme-day counts."""

import numpy as np
import pandas as pd
from scipy import stats

from src.config import BASELINE, HEATWAVE_PERCENTILE, HEAVY_RAIN_MM


def compute_anomalies(yearly):
    """Compute each year's temperature anomaly relative to the baseline.

    The anomaly is the yearly mean temperature minus the city's average
    over the baseline period. Positive means warmer than normal.

    Args:
        yearly (pandas.DataFrame): Output of yearly_means().

    Returns:
        pandas.DataFrame: Same table with an extra "anomaly" column.
    """
    yearly = yearly.copy()
    start, end = BASELINE
    in_baseline = yearly["year"].between(start, end)
    baseline_mean = (
        yearly[in_baseline].groupby("city")["temp_mean"].mean()
    )
    yearly["anomaly"] = yearly["temp_mean"] - yearly["city"].map(baseline_mean)
    return yearly


def warming_trends(anomalies):
    """Fit a straight line to each city's anomalies over time.

    Args:
        anomalies (pandas.DataFrame): Output of compute_anomalies().

    Returns:
        pandas.DataFrame: One row per city with the warming rate in
        degrees C per decade, the p-value and the R-squared.
    """
    rows = []
    for city, group in anomalies.groupby("city"):
        result = stats.linregress(group["year"], group["anomaly"])
        rows.append({
            "city": city,
            "slope_per_decade": result.slope * 10,
            "p_value": result.pvalue,
            "r_squared": result.rvalue ** 2,
        })
    return pd.DataFrame(rows)


def count_hot_days(df):
    """Count days per year hotter than the city's baseline 95th percentile.

    Args:
        df (pandas.DataFrame): Daily table with city, year and temp_max.

    Returns:
        pandas.DataFrame: One row per city and year with "hot_days".
    """
    start, end = BASELINE
    baseline = df[df["year"].between(start, end)]
    thresholds = baseline.groupby("city")["temp_max"].apply(
        lambda s: np.percentile(s, HEATWAVE_PERCENTILE)
    )
    df = df.copy()
    df["is_hot"] = df["temp_max"] > df["city"].map(thresholds)
    return (
        df.groupby(["city", "year"])["is_hot"].sum()
        .reset_index(name="hot_days")
    )


def count_heavy_rain_days(df):
    """Count days per year with at least HEAVY_RAIN_MM of precipitation.

    Args:
        df (pandas.DataFrame): Daily table with city, year and precip.

    Returns:
        pandas.DataFrame: One row per city and year with "heavy_rain_days".
    """
    df = df.copy()
    df["is_heavy"] = df["precip"] >= HEAVY_RAIN_MM
    return (
        df.groupby(["city", "year"])["is_heavy"].sum()
        .reset_index(name="heavy_rain_days")
    )