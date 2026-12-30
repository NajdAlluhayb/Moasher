import pandas as pd

# Load data
df = pd.read_csv("coffee_sales.csv")

# Validate data
if df.isnull().any().any():
    raise ValueError("Missing values detected.")

if df.duplicated().any():
    raise ValueError("Duplicate records detected.")

# Process data
df["Revenue"] = df["Quantity"] * df["Price"]
df["Hour"] = pd.to_datetime(df["Time"], format="%H:%M").dt.hour

# Export processed data
df.to_csv("processed_sales.csv", index=False)

print("Data processed successfully.")