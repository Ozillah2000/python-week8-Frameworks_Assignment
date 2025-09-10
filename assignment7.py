import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Create sample CSV if missing or empty
csv_file = "sales_data.csv"
if not os.path.exists(csv_file) or os.path.getsize(csv_file) == 0:
    print("⚠️ sales_data.csv not found or empty. Creating sample data...")
    sample_data = """Date,Region,Sales
2025-01-01,North,1200
2025-01-02,South,1500
2025-01-03,East,900
2025-01-04,West,1100
2025-01-05,North,1700
2025-01-06,South,1600
2025-01-07,East,1300
"""
    with open(csv_file, "w") as f:
        f.write(sample_data)

# Step 2: Load dataset
df = pd.read_csv(csv_file, parse_dates=["Date"])

# Step 3: Explore data
print("\nFirst 5 rows:\n", df.head())
print("\nDataset Info:")
print(df.info())
print("\nMissing Values:\n", df.isnull().sum())

# Step 4: Basic statistics
print("\nBasic Statistics:\n", df.describe())

# Step 5: Grouping example
avg_sales_by_region = df.groupby("Region")["Sales"].mean()
print("\nAverage Sales by Region:\n", avg_sales_by_region)

# Step 6: Visualizations
# Line Chart - Sales over Time
plt.figure(figsize=(8, 5))
plt.plot(df["Date"], df["Sales"], marker="o")
plt.title("Sales Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# Bar Chart - Average Sales by Region
avg_sales_by_region.plot(kind="bar", title="Average Sales by Region")
plt.ylabel("Average Sales")
plt.show()

# Histogram - Sales Distribution
df["Sales"].plot(kind="hist", bins=5, title="Sales Distribution")
plt.xlabel("Sales")
plt.show()

# Scatter Plot - Date vs Sales
plt.scatter(df["Date"], df["Sales"])
plt.title("Date vs Sales")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()
