
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create graphs folder
os.makedirs("Task2_EDA/graphs", exist_ok=True)

# Step 1: Load dataset
df = pd.read_csv("Task2_EDA/sales_data.csv")

print("\n========== EXPLORATORY DATA ANALYSIS ==========")

# Step 2: Display dataset
print("\nFIRST FIVE RECORDS")
print(df.head())

# Step 3: Dataset information
print("\nDATASET INFORMATION")
df.info()

# Step 4: Statistical summary
print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

# Step 5: Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 6: Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Step 7: Product-wise sales
product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print("\nPRODUCT-WISE SALES")
print(product_sales)

# Step 8: Category-wise sales
category_sales = df.groupby("Category")["Sales"].sum()

print("\nCATEGORY-WISE SALES")
print(category_sales)

# Step 9: City-wise sales
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

print("\nCITY-WISE SALES")
print(city_sales)

# Step 10: Correlation analysis
print("\nCORRELATION MATRIX")
print(df[["Quantity", "Unit_Price", "Sales", "Customer_Age"]].corr())

# Step 11: Outlier detection using IQR
Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)
IQR = Q3 - Q1

outliers = df[
    (df["Sales"] < Q1 - 1.5 * IQR) |
    (df["Sales"] > Q3 + 1.5 * IQR)
]

print("\nSALES OUTLIERS")
print(outliers)

# Step 12: Visualization 1 - Product sales
plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Task2_EDA/graphs/product_sales.png")
plt.close()

# Step 13: Visualization 2 - Category sales
plt.figure(figsize=(7, 7))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category-wise Sales Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("Task2_EDA/graphs/category_sales.png")
plt.close()

# Step 14: Visualization 3 - Sales distribution
plt.figure(figsize=(9, 5))
sns.histplot(df["Sales"], bins=8, kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("Task2_EDA/graphs/sales_distribution.png")
plt.close()

# Step 15: Visualization 4 - Quantity vs Sales
plt.figure(figsize=(9, 5))
sns.scatterplot(data=df, x="Quantity", y="Sales", hue="Category")
plt.title("Quantity vs Sales")
plt.tight_layout()
plt.savefig("Task2_EDA/graphs/quantity_sales.png")
plt.close()

# Step 16: Visualization 5 - Sales outliers
plt.figure(figsize=(8, 5))
sns.boxplot(y=df["Sales"])
plt.title("Sales Outlier Detection")
plt.tight_layout()
plt.savefig("Task2_EDA/graphs/sales_outliers.png")
plt.close()

# Step 17: Business insights
print("\n========== BUSINESS INSIGHTS ==========")
print("Highest selling product:", product_sales.idxmax())
print("Highest revenue category:", category_sales.idxmax())
print("Highest revenue city:", city_sales.idxmax())
print("Total revenue:", df["Sales"].sum())
print("Average sales:", df["Sales"].mean())

print("\nALL GRAPHS SAVED SUCCESSFULLY!")
print("TASK 2 COMPLETED SUCCESSFULLY!")
