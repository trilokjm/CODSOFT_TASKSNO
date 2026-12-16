
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
GRAPH_DIR = BASE_DIR / "graphs"
GRAPH_DIR.mkdir(exist_ok=True)

# Visualization style
sns.set_theme(style="whitegrid")

# Step 1: Load customer dataset
df = pd.read_csv(BASE_DIR / "customer_data.csv")

print("\nCUSTOMER DATASET")
print(df.head())

# Step 2: Inspect dataset
print("\nDATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 3: Clean dataset
df.drop_duplicates(inplace=True)

numeric_columns = [
    "Age", "Total_Purchases",
    "Total_Spend", "Last_Purchase_Days_Ago"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Total_Purchases"] = df["Total_Purchases"].fillna(0)
df["Total_Spend"] = df["Total_Spend"].fillna(0)
df["Last_Purchase_Days_Ago"] = (
    df["Last_Purchase_Days_Ago"].fillna(
        df["Last_Purchase_Days_Ago"].median()
    )
)

df["City"] = df["City"].fillna("Unknown")
df["Gender"] = df["Gender"].fillna("Unknown")
df["Preferred_Category"] = (
    df["Preferred_Category"].fillna("Unknown")
)

# Step 4: Create age groups
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 25, 35, 45, 60, 100],
    labels=[
        "18-25", "26-35", "36-45",
        "46-60", "60+"
    ]
)

# Step 5: Customer segmentation
def segment_customer(row):
    if row["Total_Spend"] >= 50000 or row["Total_Purchases"] >= 10:
        return "High Value"
    elif row["Total_Spend"] >= 25000 or row["Total_Purchases"] >= 5:
        return "Regular"
    else:
        return "Occasional"

df["Customer_Segment"] = df.apply(
    segment_customer, axis=1
)

# Step 6: Customer analysis
print("\nCUSTOMER SEGMENTATION")
print(df["Customer_Segment"].value_counts())

print("\nAVERAGE SPENDING BY AGE GROUP")
print(df.groupby(
    "Age_Group", observed=True
)["Total_Spend"].mean())

print("\nCITY-WISE REVENUE")
print(df.groupby("City")["Total_Spend"].sum())

print("\nPREFERRED PRODUCT CATEGORY")
print(df["Preferred_Category"].value_counts())

# Step 7: Identify valuable customer groups
valuable = df[df["Customer_Segment"] == "High Value"]

print("\nHIGH VALUE CUSTOMERS")
print(valuable[
    ["Customer_ID", "City", "Total_Purchases", "Total_Spend"]
])

print("\nMOST VALUABLE CITY")
print(df.groupby("City")["Total_Spend"].sum().idxmax())

print("\nTOTAL CUSTOMER SPENDING")
print(df["Total_Spend"].sum())

# Step 8: Save analyzed dataset
df.to_csv(
    BASE_DIR / "analyzed_customer_data.csv",
    index=False
)

# Step 9: Create visualizations

# Chart 1: Customer age distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Age"], bins=8, kde=True)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "age_distribution.png")
plt.close()

# Chart 2: Customer segmentation
plt.figure(figsize=(8, 5))
sns.countplot(
    data=df,
    x="Customer_Segment",
    hue="Customer_Segment",
    order=["High Value", "Regular", "Occasional"],
    palette="viridis",
    legend=False
)
plt.title("Customer Segmentation")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "customer_segments.png")
plt.close()

# Chart 3: City-wise spending
city_sales = df.groupby("City")["Total_Spend"].sum().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(
    data=city_sales,
    x="City",
    y="Total_Spend",
    hue="City",
    palette="mako",
    legend=False
)
plt.title("City-wise Customer Spending")
plt.xlabel("City")
plt.ylabel("Total Spending")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "city_spending.png")
plt.close()

# Chart 4: Preferred category
category_sales = df.groupby(
    "Preferred_Category"
)["Total_Spend"].sum()

plt.figure(figsize=(7, 7))
plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Spending by Preferred Category")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "category_distribution.png")
plt.close()

# Chart 5: Age group vs spending
age_sales = df.groupby(
    "Age_Group", observed=True
)["Total_Spend"].mean().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(
    data=age_sales,
    x="Age_Group",
    y="Total_Spend",
    hue="Age_Group",
    palette="crest",
    legend=False
)
plt.title("Average Spending by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Average Spending")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "age_group_spending.png")
plt.close()

# Step 10: Marketing recommendations
print("\nMARKETING RECOMMENDATIONS")

print("1. Offer loyalty rewards to high-value customers.")
print("2. Provide personalized discounts based on preferred categories.")
print("3. Target occasional customers with promotional campaigns.")
print("4. Focus marketing campaigns on high-revenue cities.")
print("5. Use age-group preferences for targeted advertising.")

print("\nALL GRAPHS SAVED SUCCESSFULLY!")
print("TASK 4 COMPLETED SUCCESSFULLY!")
