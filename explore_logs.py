import pandas as pd 

df = pd.read_csv("network_logs.csv")

df['timestamp']= pd.to_datetime(df["timestamp"])

print("=== 1. FIRST 5 ROWS ===")
print(df.head())

print("\n=== 2. DATASET INFO ===")
print(f"Total Rows: {len(df)}")
print(f"Columns: {list(df.columns)}")
print("\nMissing  values :")
print(df.isnull().sum())

print("\n === 3. SUCCESS VS FAILED ===")
print(df["status"].value_counts())

print("\n === 4 .TOP 5 MOST  ACTIVE IP ADDRESS ===")
print(df["source_ip"].value_counts().head(5))

print("\n === 5. TOP 5 TARGETED PORTS === ")
print(df["port"].value_counts().head(5))

print("\n === 6. BASIC STATS ON BYTES SENT ===")
print(df["bytes_sent"].describe())

