# smart-grid-energy-pipeline# Smart Grid Energy Aggregation

Local energy consumption processing pipeline using Python, Pandas, and PyArrow on `household_power_consumption.txt`.

- **Processed rows:** 2,049,280
- **Hourly rows (`hourly_agg.parquet`):** 34,589
- **Daily rows (`daily_agg.parquet`):** 1,442
- **Cold Start (`total_elapsed_sec`):** 0.7515s (compute & write: 0.1733s)
- **Warm Run (`total_elapsed_sec`):** 0.1921s (compute & write: 0.1196s)
