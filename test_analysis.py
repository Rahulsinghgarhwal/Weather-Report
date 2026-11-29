from src.data_loader import load_all_cities
from src.cleaning import clean_data, add_time_columns, yearly_means
from src.analysis import (compute_anomalies, warming_trends,
                          count_hot_days, count_heavy_rain_days)

df = add_time_columns(clean_data(load_all_cities()))
anomalies = compute_anomalies(yearly_means(df))
print(warming_trends(anomalies).round(3))
print(count_hot_days(df).groupby("city").tail(3))
print(count_heavy_rain_days(df).groupby("city").tail(3))