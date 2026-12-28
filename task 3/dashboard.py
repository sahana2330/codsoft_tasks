

# ============================================
# SALES PERFORMANCE - DATA VISUALIZATION
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set chart style
sns.set_theme(style="whitegrid")

# ============================================
# 1. LOAD DATASET
# ============================================

df = pd.read_csv("dataset.csv", encoding="latin1")

print("\n========== SALES PERFORMANCE DASHBOARD ==========")

print("\nFIRST FIVE RECORDS")
print(df.head())

print("\nDATASET INFORMATION")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nTOTAL SALES:", round(df["Sales"].sum(), 2))
print("TOTAL PROFIT:", round(df["Profit"].sum(), 2))

# Convert Order Date
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed"
)

# ============================================
# 2. BAR CHART - SALES BY CATEGORY
# ============================================

sales_category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
sns.barplot(
    x=sales_category.index,
    y=sales_category.values
)

plt.title("Sales by Product Category", fontsize=15)
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# ============================================
# 3. LINE CHART - MONTHLY SALES
# ============================================

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12, 5))
plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend", fontsize=15)
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()
plt.show()

# ============================================
# 4. PIE CHART - SALES BY REGION
# ============================================

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(7, 7))
plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Region", fontsize=15)
plt.tight_layout()
plt.show()

# ============================================
# 5. HISTOGRAM - PROFIT DISTRIBUTION
# ============================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["Profit"],
    bins=30,
    edgecolor="black"
)

plt.title("Profit Distribution", fontsize=15)
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ============================================
# 6. SCATTER PLOT - SALES VS PROFIT
# ============================================

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    alpha=0.6
)

plt.title("Sales vs Profit Analysis", fontsize=15)
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# ============================================
# 7. FINAL SUMMARY
# ============================================

print("\n========== FINAL PROJECT INSIGHTS ==========")

print("Total Orders:", df["Order ID"].nunique())
print("Total Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))

print(
    "Best Selling Category:",
    sales_category.idxmax()
)

print(
    "Highest Sales Region:",
    region_sales.idxmax()
)

print("\nALL FIVE VISUALIZATIONS CREATED SUCCESSFULLY!")
