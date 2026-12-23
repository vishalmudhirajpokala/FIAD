import pandas as pd
import numpy as np

# STEP 1: Create a real-world style retail dataset
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile",
                "Tablet", "Laptop", "Mobile", "Tablet", "Laptop"],
    "Category": ["Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Electronics",
                 "Electronics"],
    "Quantity": [2, 3, 1, 2, np.nan, 4, 2, 3, 1, 2],
    "Price": [50000, 20000, 15000, 50000, 20000,
              15000, 50000, np.nan, 15000, 50000],
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03",
             "2026-01-04", "2026-01-05", "2026-01-06",
             "2026-01-07", "2026-01-08", "2026-01-09",
             "2026-01-10"]
}

df = pd.DataFrame(data)

# Add duplicate and incorrect data for cleaning demonstration
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
df.loc[10, "Quantity"] = -2

print("ORIGINAL DATASET")
print(df)

# STEP 2: Inspect dataset
print("\nDATASET INFORMATION")
print(df.info())

print("\nFIRST FIVE RECORDS")
print(df.head())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# STEP 3: Handle missing values
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Price"] = df["Price"].fillna(
    df["Price"].median()
)

# STEP 4: Remove duplicate records
df = df.drop_duplicates()

# STEP 5: Correct data types
df["Order_ID"] = df["Order_ID"].astype(int)
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)
df["Date"] = pd.to_datetime(df["Date"])

# STEP 6: Handle incorrect values
df = df[df["Quantity"] > 0]
df = df[df["Price"] > 0]

# STEP 7: Create total sales column
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nCLEANED DATASET")
print(df)

# STEP 8: Filter data
print("\nFILTERED DATA (PRICE ABOVE 20000)")
filtered_data = df[df["Price"] > 20000]
print(filtered_data)

# STEP 9: Sort data
print("\nSORTED DATA BY TOTAL SALES")
sorted_data = df.sort_values(
    by="Total_Sales", ascending=False
)
print(sorted_data)

# STEP 10: Group and aggregate data
print("\nGROUP BY PRODUCT")
grouped_data = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Total_Sales", "sum"),
    Average_Price=("Price", "mean")
)
print(grouped_data)

# STEP 11: NumPy vectorised calculation
numbers = np.array([10, 20, 30, 40, 50])

vector_result = numbers * 2

print("\nNUMPY VECTORIZED RESULT")
print(vector_result)

# STEP 12: Equivalent Python loop
loop_result = []

for number in numbers:
    loop_result.append(number * 2)

print("\nPYTHON LOOP RESULT")
print(loop_result)

# STEP 13: Compare results
print("\nCOMPARISON")
print("NumPy Result:", vector_result.tolist())
print("Python Loop Result:", loop_result)

if vector_result.tolist() == loop_result:
    print("Both results are equal!")

# STEP 14: Save cleaned dataset
df.to_csv("cleaned_retail_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("PROGRAM EXECUTED SUCCESSFULLY!")
