import pandas as pd

file_path = "data/raw/2019-Nov.csv"

print("Profiling event types across chunks...")

# Process in chunks of 500,000 rows to keep memory usage low
chunk_size = 500_000
event_counts = pd.Series(dtype="int64")
total_rows = 0

for i, chunk in enumerate(pd.read_csv(file_path, chunksize=chunk_size, usecols=["event_type"])):
    counts = chunk["event_type"].value_counts()
    event_counts = event_counts.add(counts, fill_value=0)
    total_rows += len(chunk)
    print(f"Processed chunk {i + 1} ({total_rows:,} rows so far)...")

print("\n--- DATASET PROFILE SUMMARY ---")
print(f"Total rows in dataset: {total_rows:,}")
print("\nEvent counts breakdown:")
print(event_counts.astype(int))
print("\nPercentage breakdown:")
print((event_counts / total_rows * 100).round(2).astype(str) + " %")