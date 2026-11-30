"""Plotting functions for the weather analysis."""

import matplotlib.pyplot as plt
import seaborn as sns

from src.config import HEATWAVE_PERCENTILE

ROLLING_YEARS = 10
DAYS_PER_YEAR = 365


def plot_anomalies(anomalies):
    """Plot the 10-year rolling mean temperature anomaly for each city.

    Args:
        anomalies (pandas.DataFrame): Output of compute_anomalies().

    Returns:
        matplotlib.figure.Figure: The finished figure.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, group in anomalies.groupby("city"):
        smooth = group["anomaly"].rolling(ROLLING_YEARS, center=True).mean()
        ax.plot(group["year"], smooth, label=city)
    ax.axhline(0, color="black", linewidth=1)
    ax.set_title("Temperature anomaly vs 1961-1990 (10-year rolling mean)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Anomaly (°C)")
    ax.legend()
    return fig


def plot_heatmap(climatology):
    """Draw a heatmap of average temperature by city and month.

    Args:
        climatology (pandas.DataFrame): Output of monthly_climatology().

    Returns:
        matplotlib.figure.Figure: The finished figure.
    """
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.heatmap(climatology, annot=True, fmt=".0f", cmap="coolwarm",
                cbar_kws={"label": "Mean temperature (°C)"}, ax=ax)
    ax.set_title("Average temperature by month")
    ax.set_xlabel("Month")
    ax.set_ylabel("")
    return fig


def plot_warming_rates(trends):
    """Draw a bar chart of the warming rate of each city.

    Args:
        trends (pandas.DataFrame): Output of warming_trends().

    Returns:
        matplotlib.figure.Figure: The finished figure.
    """
    trends = trends.sort_values("slope_per_decade")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(trends["city"], trends["slope_per_decade"], color="tomato")
    ax.set_title("Warming rate, 1950-2025")
    ax.set_xlabel("City")
    ax.set_ylabel("Trend (°C per decade)")
    return fig


def plot_hot_days(hot_days):
    """Plot the number of hot days per year for each city.

    Args:
        hot_days (pandas.DataFrame): Output of count_hot_days().

    Returns:
        matplotlib.figure.Figure: The finished figure.
    """
    expected = DAYS_PER_YEAR * (100 - HEATWAVE_PERCENTILE) / 100
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, group in hot_days.groupby("city"):
        ax.plot(group["year"], group["hot_days"], label=city)
    ax.axhline(expected, color="black", linestyle="--",
               label="Expected by chance")
    ax.set_title("Days hotter than the 1961-1990 95th percentile")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of days")
    ax.legend()
    return fig


def plot_heavy_rain(heavy_rain):
    """Plot the average yearly heavy-rain days for each decade and city.

    Args:
        heavy_rain (pandas.DataFrame): Output of count_heavy_rain_days().

    Returns:
        matplotlib.figure.Figure: The finished figure.
    """
    heavy_rain = heavy_rain.copy()
    heavy_rain["decade"] = heavy_rain["year"] // 10 * 10
    table = heavy_rain.pivot_table(
        index="decade",
        columns="city",
        values="heavy_rain_days",
        aggfunc="mean",
    )
    fig, ax = plt.subplots(figsize=(10, 5))
    table.plot(kind="bar", ax=ax)
    ax.set_title("Heavy-rain days per year (at least 20 mm), by decade")
    ax.set_xlabel("Decade")
    ax.set_ylabel("Average days per year")
    return fig
