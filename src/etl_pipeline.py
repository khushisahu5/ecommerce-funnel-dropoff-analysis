import pandas as pd
from sqlalchemy import create_engine
import time

# --- 1. DATABASE CONFIGURATION ---
# Replace 'YOUR_PASSWORD' with your actual MySQL root password
DB_USER = "root"
DB_PASS = "sqldata"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "ecommerce_analytics"

# Create the SQLAlchemy engine connection
connection_url = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_url)

# --- 2. ETL INGESTION CONFIGURATION ---
file_path = "data/raw/2019-Nov.csv"
target_rows = 1_000_000   # Load 1 million high-quality rows for analysis
chunk_size = 100_000      # Read & write in chunks of 100k to maintain low memory usage
total_inserted = 0

print(f"Starting ETL Pipeline: Ingesting {target_rows:,} rows into '{DB_NAME}.raw_events'...")
start_time = time.time()

# --- 3. STREAMING, CLEANING & BATCH INSERTION ---
for i, chunk in enumerate(pd.read_csv(file_path, chunksize=chunk_size)):
    # Data Cleaning:
    # A. Drop rows missing a user_session (unusable for funnels)
    clean_chunk = chunk.dropna(subset=["user_session"]).copy()

    # B. Fix datetime format (strip ' UTC' so MySQL DATETIME accepts it)
    clean_chunk["event_time"] = clean_chunk["event_time"].str.replace(" UTC", "")
    clean_chunk["event_time"] = pd.to_datetime(clean_chunk["event_time"])

    # C. Fill blank categories and brands with 'Unknown'
    clean_chunk["category_code"] = clean_chunk["category_code"].fillna("unknown")
    clean_chunk["brand"] = clean_chunk["brand"].fillna("unknown")

    # Insert batch into MySQL
    clean_chunk.to_sql(
        name="raw_events",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=10_000,
        method="multi"
    )

    total_inserted += len(clean_chunk)
    print(f"Batch {i + 1} completed | {total_inserted:,} rows inserted...")

    if total_inserted >= target_rows:
        break

elapsed = round(time.time() - start_time, 2)
print(f"\nETL completed successfully in {elapsed} seconds!")
print(f"Total rows in MySQL raw_events: {total_inserted:,}")