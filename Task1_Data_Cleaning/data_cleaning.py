
import pandas as pd
import numpy as np

# Step 1: Load the dataset
df = pd.read_csv("Task1_Data_Cleaning/raw_sales_data.csv")

print("ORIGINAL DATASET")
print(df)

# Step 2: Inspect dataset
print("\nDATASET INFORMATION")
print(df.info())

# Step 3: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 4: Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Step 5: Remove duplicates
df = df.drop_duplicates()

# Step 6: Handle missing values
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)
df["Price"] = df["Price"].fillna(
    df["Price"].median()
)

# Step 7: Standardize text entries
df["City"] = df["City"].str.strip().str.title()
df["Product"] = df["Product"].str.strip().str.title()

# Step 8: Correct data types
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

df["Quantity"] = df["Quantity"].astype(int)

# Step 9: Remove invalid dates
df = df.dropna(subset=["Order_Date"])

# Step 10: Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

# Step 11: Display final results
print("\nCLEANED DATASET")
print(df)

print("\nFINAL MISSING VALUES")
print(df.isnull().sum())

print("\nFINAL DUPLICATES")
print(df.duplicated().sum())

print("\nTASK 1 COMPLETED SUCCESSFULLY!")
