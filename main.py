import os
import pandas as pd
df = pd.read_csv("data/indian_population.csv")
state_info = pd.read_csv("data/state_info.csv")
print("\n--- First 10 Rows ---")
print(df.head(10))

print("\n--- Dataset Shape (rows, columns) ---")
print(df.shape)

print("\n--- Column Data Types ---")
print(df.dtypes)

print("\n--- Dataset Information ---")
df.info()

karnataka_data = df[df["State"] == "Karnataka"]

print("\n--- Karnataka Records ---")
print(karnataka_data)
state_population = df.groupby("State")["Population"].sum()

print("\n--- Total Population by State ---")
print(state_population)


average_population = df.groupby("State")["Population"].mean()

print("\n--- Average Population by State ---")
print(average_population)

merged_data = pd.merge(
    df,
    state_info,
    on="State",
    how="left"
)

print("\n--- Merged Dataset ---")
print(merged_data)

pivot_data = pd.pivot_table(
    df,
    values="Population",
    index="State",
    columns="Year",
    aggfunc="sum",
    fill_value=0
)

print("\n--- Population Pivot Table ---")
print(pivot_data)

cleaned_data = merged_data.copy()


cleaned_data = cleaned_data.drop_duplicates()

cleaned_data = cleaned_data.dropna()

cleaned_data = cleaned_data.reset_index(drop=True)

print("\n--- Cleaned Dataset ---")
print(cleaned_data)

os.makedirs("output", exist_ok=True)

csv_path = "output/cleaned_population.csv"
cleaned_data.to_csv(csv_path, index=False)
parquet_path = "output/cleaned_population.parquet"
cleaned_data.to_parquet(parquet_path, index=False)

print("\nCSV and Parquet files exported successfully.")

csv_size = os.path.getsize(csv_path)
parquet_size = os.path.getsize(parquet_path)

print("\n--- File Size Comparison ---")
print(f"CSV: {csv_size:,} bytes ({csv_size / 1024:.2f} KB)")
print(f"Parquet: {parquet_size:,} bytes ({parquet_size / 1024:.2f} KB)")

if csv_size > parquet_size:
    print("Parquet is smaller for this dataset.")
elif csv_size < parquet_size:
    print("CSV is smaller for this dataset.")
else:
    print("Both files have the same size.")

print("\nPandas Day 2 practical completed successfully!")
