import json
import time
from pathlib import Path
import pandas as pd

IN_FILE = Path("data/cleaned_energy.parquet")
OUT_DIR = Path("outputs/amani_spark")
OUT_DIR.mkdir(parents=True, exist_ok=True)

t0 = time.perf_counter()
df = pd.read_parquet(IN_FILE, columns=["datetime", "Global_active_power"])
df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
df = df.dropna(subset=["datetime", "Global_active_power"]).set_index("datetime")

t_comp = time.perf_counter()
hourly = (
    df["Global_active_power"]
    .resample("1h")
    .agg(reading_count="count", avg_power="mean", sum_power="sum", std_power="std", max_power="max")
    .dropna(subset=["reading_count"])
    .reset_index()
)
daily = (
    df["Global_active_power"]
    .resample("1D")
    .agg(reading_count="count", avg_power="mean", sum_power="sum", std_power="std", max_power="max")
    .dropna(subset=["reading_count"])
    .reset_index()
)

hourly.to_parquet(OUT_DIR / "hourly_agg.parquet", index=False)
daily.to_parquet(OUT_DIR / "daily_agg.parquet", index=False)

t1 = time.perf_counter()
metrics = {
    "rows_processed": int(len(df)),
    "total_elapsed_sec": round(t1 - t0, 4),
    "compute_and_write_sec": round(t1 - t_comp, 4),
    "hourly_rows": int(len(hourly)),
    "daily_rows": int(len(daily)),
}
(OUT_DIR / "spark_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
print(json.dumps(metrics, indent=2))