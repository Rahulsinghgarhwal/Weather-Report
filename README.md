# Weather Report

Analysis of 76 years (1950-2025) of daily weather in five cities with
different climates: Milan, Oslo, Cairo, Singapore and New York. It asks how
the climate has changed: warming rates, very hot days and heavy rain.

[Open the notebook in Colab](https://colab.research.google.com/github/Rahulsinghgarhwal/Weather-Report/blob/main/weather_report.ipynb)

## Research questions
1. How do the seasons differ between the cities?
2. How fast is each city warming?
3. Are very hot days becoming more frequent?
4. Is heavy rain becoming more frequent?

## Data
Open-Meteo Historical Weather API (https://open-meteo.com): daily mean and
maximum temperature and total precipitation, 1950-2025, for five cities.
Data is downloaded automatically on first run and cached as CSV files in
`data/` (ignored by Git). The loader handles network errors and API rate
limits (HTTP 429): if a city fails, the others still load.

## Libraries
| Library | Used for |
|---|---|
| requests | calling the Open-Meteo API |
| pandas | cleaning, grouping and reshaping the data |
| numpy | percentile thresholds for hot days |
| scipy | linear regression for the warming trends |
| matplotlib | figures |
| seaborn | the heatmap |

Exact versions are listed in requirements.txt.

## Setup
    git clone https://github.com/Rahulsinghgarhwal/Weather-Report.git
    cd Weather-Report
    python -m venv .venv
    .venv\Scripts\activate      (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt

## Run
Open `weather_report.ipynb` (in Jupyter, VS Code or Colab) and choose Run All.
The first run downloads the data, which can take a few minutes because the
API limits requests. In Colab, the first cell clones the repository.

## Project structure
    Weather-Report/
    ├── src/
    │   ├── config.py        # cities, dates, thresholds
    │   ├── data_loader.py   # download, CSV cache, merge cities
    │   ├── cleaning.py      # types, missing values, year/month/season
    │   ├── analysis.py      # anomalies, trends, extreme-day counts
    │   └── plots.py         # figures (matplotlib, seaborn)
    ├── weather_report.ipynb # presentation of the results
    ├── requirements.txt
    └── README.md

The code in `src/` is plain Python with no notebook code in it, so it can be
reused in a notebook or a script.

## Methods
- Anomaly: yearly mean temperature minus the city's 1961-1990 average.
- Trend: linear regression (scipy.stats.linregress) of anomaly on year,
  reported in °C per decade with its p-value.
- Hot day: daily maximum above the city's 95th percentile in 1961-1990.
- Heavy-rain day: at least 20 mm of precipitation.

## Key findings
- All five cities warmed: Milan +0.41 and Oslo +0.40 °C per decade,
  New York +0.21, Cairo +0.20, Singapore +0.09 (all p < 0.001).
- Hot days are several times more frequent than the ~18 per year expected
  by chance (for example Milan about 57 in recent years).
- Heavy rain varies by city: Singapore shows the clearest increase in recent decades, Milan fluctuates without a clear trend, and Cairo has almost no days of 20 mm or more. Rainfall is noisier than temperature, so these results are less certain.

## Limitations
- Reanalysis data at one grid point per city, not station readings;
  precipitation is less reliable than temperature.
- Only five cities.
- Singapore's hot-day count is very high because its temperatures vary little.

## Author
Rahul Singh Garhwal
