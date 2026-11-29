"""Clean the raw weather data and add time-based columns."""

import pandas as pd

COLUMN_NAMES = {
    "time": "date",
    "temperature_2m_mean": "temp_mean",
    "temperature_2m_max": "temp_max",
    "precipitation_sum": "precip",
}
SEASONS = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Spring", 4: "Spring", 5: "Spring",
    6: "Summer", 7: "Summer", 8: "Summer",
    9: "Autumn", 10: "Autumn", 11: "Autumn",
}


def clean_data(df):
    """Rename columns, fix types, and remove duplicate or missing rows.

    Args:
        df (pandas.DataFrame): Raw table from the data loader.

    Returns:
        pandas.DataFrame: Clean table sorted by city and date.
    """
    df = df.rename(columns=COLUMN_NAMES)
    df["date"] = pd.to_datetime(df["date"])
    df = df.drop_duplicates(subset=["city", "date"])

    missing = df[["temp_mean", "temp_max", "precip"]].isna().sum()
    print("Missing values per column:")
    print(missing)

    df = df.dropna(subset=["temp_mean", "temp_max", "precip"])
    return df.sort_values(["city", "date"]).reset_index(drop=True)


def add_time_columns(df):
    """Add year, month and season columns derived from the date.

    Args:
        df (pandas.DataFrame): Clean table with a "date" column.

    Returns:
        pandas.DataFrame: Copy of the table with three new columns.
    """
    df = df.copy()
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["season"] = df["month"].map(SEASONS)
    return df


def yearly_means(df):
    """Compute the mean temperature and total rain per city and year.

    Args:
        df (pandas.DataFrame): Table with "city" and "year" columns.

    Returns:
        pandas.DataFrame: One row per city and year.
    """
    return (
        df.groupby(["city", "year"])
        .agg(temp_mean=("temp_mean", "mean"), precip_total=("precip", "sum"))
        .reset_index()
    )


def monthly_climatology(df):
    """Build a city-by-month table of average temperatures (for a heatmap).

    Args:
        df (pandas.DataFrame): Table with "city" and "month" columns.

    Returns:
        pandas.DataFrame: Cities as rows, months 1-12 as columns.
    """
    return df.pivot_table(
        index="city", columns="month", values="temp_mean", aggfunc="mean"
    )