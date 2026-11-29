"""Project-wide constants."""

CITIES = {
    "Milan": (45.46, 9.19),
    "Oslo": (59.91, 10.75),
    "Cairo": (30.04, 31.24),
    "Singapore": (1.35, 103.82),
    "New York": (40.71, -74.01),
}
START_DATE = "1950-01-01"
END_DATE = "2025-12-31"
BASELINE = (1961, 1990)
DATA_DIR = "data"
DAILY_VARIABLES = "temperature_2m_mean,temperature_2m_max,precipitation_sum"
HEATWAVE_PERCENTILE = 95
HEAVY_RAIN_MM = 20