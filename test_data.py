from src.data_fetcher import fetch_satellite_data
from src.data_cleaner import clean_satellite_data

# Step 1: Fetch satellite data
df = fetch_satellite_data()

# Step 2: Clean satellite data
clean_df = clean_satellite_data(df)

# Step 3: Display results
print("\nCleaned satellite data:")
print(clean_df.head())

print("\nTotal valid satellites:", len(clean_df))

print("\nData types:")
print(clean_df.dtypes)