
import pandas as pd
from pathlib import Path
from time import perf_counter

DATA_DIR = Path(__file__).resolve().parent / "data"

SOURCE = DATA_DIR / "citibike_cleanedfile.parquet"
OUTPUT = DATA_DIR / "citibike_optimized.parquet"

start = perf_counter()

# Load existing Parquet dataset
df = pd.read_parquet(SOURCE)

original_rows = len(df)
original_mean = df["Trip Duration (Mins)"].mean()
original_memory = df.memory_usage(deep=True).sum() / 1024**2

# Remove unnecessary index columns
df = df.loc[:, ~df.columns.str.startswith("Unnamed")]

# Optimize timestamps
for col in ["Started At", "Ended At"]:
    df[col] = pd.to_datetime(df[col])

# Optimize repeated categorical values
categorical_columns = [
    "Member Casual",
    "Rideable Type",
    "Start Station Name",
    "End Station Name",
    "Start Station Id",
    "End Station Id"
]

for col in categorical_columns:
    df[col] = df[col].astype("category")

# Precompute temporal variables
df["Hour"] = df["Started At"].dt.hour.astype("Int8")
df["End Hour"] = df["Ended At"].dt.hour.astype("Int8")

# Calculate optimized memory consumption
optimized_memory = df.memory_usage(deep=True).sum() / 1024**2

# Export optimized dataset
df.to_parquet(
    OUTPUT,
    engine="pyarrow",
    compression="zstd",
    index=False
)

# Verify saved dataset
verified = pd.read_parquet(OUTPUT)

assert len(verified) == original_rows
assert verified["Trip Duration (Mins)"].mean() == original_mean

# Normalize categorical storage types for validation
for col in categorical_columns:
    pd.testing.assert_series_equal(
        df[col].astype("string"),
        verified[col].astype("string"),
        check_exact=True
    )

# Verify all remaining columns
pd.testing.assert_frame_equal(
    df.drop(columns=categorical_columns),
    verified.drop(columns=categorical_columns),
    check_exact=True
)

del verified

# Report results
print("\n" + "=" * 45)
print("CITI BIKE DATA OPTIMIZATION")
print("=" * 45)

print(f"Records retained: {len(df):,}")
print(f"Original memory: {original_memory:.2f} MB")
print(f"Optimized memory: {optimized_memory:.2f} MB")
print(f"Memory saved: {original_memory - optimized_memory:.2f} MB")

reduction = (1 - optimized_memory / original_memory) * 100

print(f"Memory reduction: {reduction:.2f}%")

print(f"\nOriginal file: {SOURCE.stat().st_size / 1024**2:.2f} MB")
print(f"Optimized file: {OUTPUT.stat().st_size / 1024**2:.2f} MB")

print(f"\nProcessing time: {perf_counter() - start:.2f} seconds")
print("Validation passed.")
print("=" * 45)
