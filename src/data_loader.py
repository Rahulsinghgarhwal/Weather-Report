"""Download and cache daily weather data from Open-Meteo."""

import os

import pandas as pd
import requests

from src.config import CITIES, DATA_DIR, DAILY_VARIABLES, END_DATE, START_DATE

API_URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_city_data(city, lat, lon, start_date, end_date):
    """Download daily weather data for one city from the Open-Meteo API.

    Args:
        city (str): City name.
        lat (float): Latitude.
        lon (float): Longitude.
        start_date (str): First day, "YYYY-MM-DD".
        end_date (str): Last day, "YYYY-MM-DD".

    Returns:
        pandas.DataFrame: One row per day, with a "city" column.

    Raises:
        RuntimeError: If the request fails or returns no data.
    """
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start_date,
        "end_date": end_date,
        "daily": DAILY_VARIABLES,
        "timezone": "auto",
    }
    try:
        response = requests.get(API_URL, params=params, timeout=60)
        response.raise_for_status()
    except requests.RequestException as err:
        raise RuntimeError(
            f"Could not download data for {city}: {err}"
        ) from err
    data = response.json()
    if "daily" not in data:
        raise RuntimeError(f"No daily data returned for {city}")

    df = pd.DataFrame(data["daily"])
    df["city"] = city
    return df


def load_city_data(city, lat, lon):
    """Load a city's data from the CSV cache, downloading it if needed.

    Args:
        city (str): City name.
        lat (float): Latitude.
        lon (float): Longitude.

    Returns:
        pandas.DataFrame: Daily weather data for the city.
    """
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, f"{city}.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    df = fetch_city_data(city, lat, lon, START_DATE, END_DATE)
    df.to_csv(path, index=False)
    return df


def load_all_cities():
    """Load data for every city in the config and combine it.

    Returns:
        pandas.DataFrame: All cities stacked in one table.

    Raises:
        RuntimeError: If no city could be loaded.
    """
    frames = []
    for city, (lat, lon) in CITIES.items():
        try:
            frames.append(load_city_data(city, lat, lon))
        except RuntimeError as err:
            print(f"Warning: {err}")
    if not frames:
        raise RuntimeError("No city data could be loaded.")
    return pd.concat(frames, ignore_index=True)
