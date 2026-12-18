# Create a Pandas DataFrame of at least 15 sales
# transactions ( Order
# _
# ID, Date, Region, Category,
# Product, Units
# Sold, Unit
# _
# _
# Price) containing
# intentional missing values ( NaN) and 2 duplicate rows.
# Remove duplicates, impute missing values using column
# median/mode, compute Total
# Sales via Series arithmetic
# _
# & data alignment, filter using loc/ iloc, and produce
# grouped summaries ( groupby + agg: sum, mean, count)
# by Region and Category along with describe().


import pandas as pd
import numpy as np

# Create DataFrame with 15 records
data = {
    "Order_ID": range(101, 116),
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03",
             "2026-01-04", "2026-01-05", "2026-01-06",
             "2026-01-07", "2026-01-08", "2026-01-09",
             "2026-01-10", "2026-01-11", "2026-01-12",
             "2026-01-13", "2026-01-14", "2026-01-15"],
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
                "Shirt", "Rice", "Mobile", "Jeans", "Wheat"],
    "Units_Sold": [2, 5, 10, np.nan, 4, 8, 3, 6, 12,
                   2, 5, np.nan, 4, 7, 9],
    "Unit_Price": [50000, 800, 60, 20000, np.nan, 50,
                   15000, 1200, 45, 50000, 800, 60,
                   np.nan, 1500, 55]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original DataFrame:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

for col in ["Date", "Region", "Category", "Product"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Calculate Total Sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\nCleaned DataFrame:")
print(df)

# Filter using loc
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# Filter using iloc
print("\nFirst 5 Records:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Group by Region and Category
print("\nRegion and Category Summary:")
print(df.groupby(["Region", "Category"]).agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Describe
print("\nStatistical Description:")
print(df.describe())

print("\nDuplicate rows removed and missing values filled successfully.")
