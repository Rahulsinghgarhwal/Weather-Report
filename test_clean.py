from src.data_loader import load_all_cities
from src.cleaning import clean_data, add_time_columns, yearly_means, monthly_climatology

df = add_time_columns(clean_data(load_all_cities()))
print(df.head())
print(df.dtypes)
print(yearly_means(df).head())
print(monthly_climatology(df).round(1))