import os

import matplotlib.pyplot as plt

from src.data_loader import load_all_cities
from src.cleaning import (clean_data, add_time_columns, yearly_means,
                          monthly_climatology)
from src.analysis import (compute_anomalies, warming_trends,
                          count_hot_days, count_heavy_rain_days)
from src.plots import (plot_anomalies, plot_heatmap, plot_warming_rates,
                       plot_hot_days, plot_heavy_rain)

df = add_time_columns(clean_data(load_all_cities()))
anomalies = compute_anomalies(yearly_means(df))
figures = {
    "anomalies": plot_anomalies(anomalies),
    "heatmap": plot_heatmap(monthly_climatology(df)),
    "warming_rates": plot_warming_rates(warming_trends(anomalies)),
    "hot_days": plot_hot_days(count_hot_days(df)),
    "heavy_rain": plot_heavy_rain(count_heavy_rain_days(df)),
}
os.makedirs("figures", exist_ok=True)
for name, fig in figures.items():
    fig.savefig(f"figures/{name}.png", dpi=150, bbox_inches="tight")
plt.show()