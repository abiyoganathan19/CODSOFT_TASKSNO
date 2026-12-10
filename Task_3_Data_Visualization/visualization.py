
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# =====================================
# 1. LOAD DATASET
# =====================================

df = pd.read_csv("Dataset/Cleaned_Superstore.csv")

print("Dataset loaded successfully!")

# Create folder to save charts
os.makedirs("Task_3_Data_Visualization/charts", exist_ok=True)

sns.set_style("whitegrid")


# =====================================
# 2. BAR CHART - SALES BY CATEGORY
# =====================================

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("Task_3_Data_Visualization/charts/bar_chart.png")
plt.show()


# =====================================
# 3. LINE CHART - SALES BY REGION
# =====================================

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="line", marker="o")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()

plt.savefig("Task_3_Data_Visualization/charts/line_chart.png")
plt.show()


# =====================================
# 4. PIE CHART - SALES DISTRIBUTION
# =====================================

plt.figure(figsize=(7, 7))

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Category")
plt.tight_layout()

plt.savefig("Task_3_Data_Visualization/charts/pie_chart.png")
plt.show()


# =====================================
# 5. HISTOGRAM - SALES DISTRIBUTION
# =====================================

plt.figure(figsize=(8, 5))

plt.hist(df["Sales"], bins=30, edgecolor="black")

plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig("Task_3_Data_Visualization/charts/histogram.png")
plt.show()


# =====================================
# 6. SCATTER PLOT - SALES VS PROFIT
# =====================================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    alpha=0.5
)

plt.title("Sales vs Profit Relationship")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig("Task_3_Data_Visualization/charts/scatter_plot.png")
plt.show()


# =====================================
# 7. FINAL MESSAGE
# =====================================

print("\n================================")
print("DATA VISUALIZATION COMPLETED!")
print("================================")

print("\nCharts created successfully:")
print("1. Bar Chart")
print("2. Line Chart")
print("3. Pie Chart")
print("4. Histogram")
print("5. Scatter Plot")

print("\nAll charts saved in:")
print("Task_3_Data_Visualization/charts/")
