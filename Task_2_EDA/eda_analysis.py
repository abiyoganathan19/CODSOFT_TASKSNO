
import pandas as pd
import numpy as np

# =====================================
# 1. LOAD THE CLEANED DATASET
# =====================================

df = pd.read_csv("Dataset/Cleaned_Superstore.csv")

print("========== DATASET OVERVIEW ==========")

# First 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION:")
df.info()

# Dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())


# =====================================
# 2. DESCRIPTIVE STATISTICS
# =====================================

print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df.describe())


# =====================================
# 3. BUSINESS SUMMARY
# =====================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
average_sales = df["Sales"].mean()
total_records = len(df)

print("\n========== BUSINESS SUMMARY ==========")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Average Sales:", round(average_sales, 2))
print("Total Records:", total_records)


# =====================================
# 4. SALES BY CATEGORY
# =====================================

category_sales = df.groupby("Category")["Sales"].sum()

print("\n========== SALES BY CATEGORY ==========")
print(category_sales)

print("\nHIGHEST SALES CATEGORY:")
print(category_sales.idxmax())


# =====================================
# 5. SALES BY REGION
# =====================================

region_sales = df.groupby("Region")["Sales"].sum()

print("\n========== SALES BY REGION ==========")
print(region_sales)

print("\nHIGHEST SALES REGION:")
print(region_sales.idxmax())


# =====================================
# 6. SALES BY CUSTOMER SEGMENT
# =====================================

segment_sales = df.groupby("Segment")["Sales"].sum()

print("\n========== SALES BY CUSTOMER SEGMENT ==========")
print(segment_sales)

print("\nBEST PERFORMING SEGMENT:")
print(segment_sales.idxmax())


# =====================================
# 7. TOP 10 CITIES BY SALES
# =====================================

city_sales = df.groupby("City")["Sales"].sum()

top_cities = city_sales.sort_values(
    ascending=False
).head(10)

print("\n========== TOP 10 CITIES BY SALES ==========")
print(top_cities)

print("\nTOTAL UNIQUE CITIES:")
print(df["City"].nunique())


# =====================================
# 8. SALES BY PRODUCT SUB-CATEGORY
# =====================================

subcategory_sales = df.groupby(
    "Sub-Category"
)["Sales"].sum()

print("\n========== SALES BY SUB-CATEGORY ==========")
print(subcategory_sales.sort_values(ascending=False))

print("\nTOP SUB-CATEGORY:")
print(subcategory_sales.idxmax())


# =====================================
# 9. PROFIT ANALYSIS
# =====================================

category_profit = df.groupby("Category")["Profit"].sum()

print("\n========== PROFIT BY CATEGORY ==========")
print(category_profit)

print("\nHIGHEST PROFIT CATEGORY:")
print(category_profit.idxmax())


# =====================================
# 10. OUTLIER DETECTION USING IQR
# =====================================

Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Sales"] < lower_limit) |
    (df["Sales"] > upper_limit)
]

print("\n========== OUTLIER ANALYSIS ==========")

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

print("Total Sales Outliers:", len(outliers))


# =====================================
# 11. DATA QUALITY CHECK
# =====================================

print("\n========== DATA QUALITY CHECK ==========")

print("Missing Values:", df.isnull().sum().sum())

print("Duplicate Records:", df.duplicated().sum())


# =====================================
# 12. FINAL SUMMARY
# =====================================

print("\n========== FINAL EDA SUMMARY ==========")

print("Total Records Analyzed:", len(df))

print("Total Sales:", round(total_sales, 2))

print("Total Profit:", round(total_profit, 2))

print("Best Category:", category_sales.idxmax())

print("Best Region:", region_sales.idxmax())

print("Best Customer Segment:", segment_sales.idxmax())

print("Top Sales City:", city_sales.idxmax())

print("Top Product Sub-Category:", subcategory_sales.idxmax())

print("Sales Outliers:", len(outliers))

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")
