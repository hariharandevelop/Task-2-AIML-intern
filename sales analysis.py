import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("sales.csv")

# -----------------------------
# BASIC INFORMATION
# -----------------------------

print("\nFirst 5 Rows")
print(df.head())

print("\nLast 5 Rows")
print(df.tail())

print("\nDataset Information")
print(df.info())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

# -----------------------------
# STATISTICS
# -----------------------------

print("\nStatistical Summary")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

# -----------------------------
# REVENUE ANALYSIS
# -----------------------------

print("\nTotal Revenue")
print(df["Revenue"].sum())

print("\nAverage Revenue")
print(df["Revenue"].mean())

print("\nMaximum Revenue")
print(df["Revenue"].max())

print("\nMinimum Revenue")
print(df["Revenue"].min())

# -----------------------------
# PROFIT ANALYSIS
# -----------------------------

print("\nTotal Profit")
print(df["Profit"].sum())

print("\nAverage Profit")
print(df["Profit"].mean())

print("\nHighest Profit")
print(df["Profit"].max())

# -----------------------------
# PRODUCT ANALYSIS
# -----------------------------

print("\nProduct Wise Revenue")

product_revenue = df.groupby("Product_Name")["Revenue"].sum()

print(product_revenue)

print("\nProduct Wise Profit")

product_profit = df.groupby("Product_Name")["Profit"].sum()

print(product_profit)

# -----------------------------
# CATEGORY ANALYSIS
# -----------------------------

print("\nCategory Wise Revenue")

category_revenue = df.groupby("Category")["Revenue"].sum()

print(category_revenue)

# -----------------------------
# CITY ANALYSIS
# -----------------------------

print("\nCity Wise Revenue")

city_revenue = df.groupby("Customer_City")["Revenue"].sum()

print(city_revenue)

# -----------------------------
# SALES CHANNEL ANALYSIS
# -----------------------------

print("\nSales Channel Revenue")

channel_revenue = df.groupby("Sales_Channel")["Revenue"].sum()

print(channel_revenue)

# -----------------------------
# NUMPY ANALYSIS
# -----------------------------

revenue = np.array(df["Revenue"])

profit = np.array(df["Profit"])

print("\nNumPy Revenue Sum")
print(np.sum(revenue))

print("\nNumPy Revenue Mean")
print(np.mean(revenue))

print("\nNumPy Revenue Maximum")
print(np.max(revenue))

print("\nNumPy Revenue Minimum")
print(np.min(revenue))

print("\nNumPy Revenue Median")
print(np.median(revenue))

print("\nNumPy Revenue Standard Deviation")
print(np.std(revenue))

print("\nNumPy Revenue Variance")
print(np.var(revenue))

# -----------------------------
# VISUALIZATION
# -----------------------------

# Product Revenue Bar Chart

plt.figure(figsize=(10,5))
product_revenue.plot(kind='bar')
plt.title("Product Wise Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Category Revenue Pie Chart

plt.figure(figsize=(8,8))
category_revenue.plot(kind='pie', autopct='%1.1f%%')
plt.title("Category Revenue Share")
plt.ylabel("")
plt.show()

# City Revenue Bar Chart

plt.figure(figsize=(8,5))
city_revenue.plot(kind='bar')
plt.title("City Wise Revenue")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.show()

# Profit Trend

plt.figure(figsize=(10,5))
plt.plot(df["Profit"], marker='o')
plt.title("Profit Trend")
plt.xlabel("Transaction")
plt.ylabel("Profit")
plt.grid(True)
plt.show()

# Revenue Histogram

plt.figure(figsize=(8,5))
plt.hist(df["Revenue"], bins=10)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.show()

# Revenue vs Profit Scatter Plot

plt.figure(figsize=(8,5))
plt.scatter(df["Revenue"], df["Profit"])
plt.title("Revenue vs Profit")
plt.xlabel("Revenue")
plt.ylabel("Profit")
plt.show()

# -----------------------------
# TOP PERFORMERS
# -----------------------------

print("\nTop Selling Product")

print(df.groupby("Product_Name")["Quantity_Sold"].sum().sort_values(ascending=False).head(1))

print("\nMost Profitable Product")

print(df.groupby("Product_Name")["Profit"].sum().sort_values(ascending=False).head(1))

print("\nBest City")

print(df.groupby("Customer_City")["Revenue"].sum().sort_values(ascending=False).head(1))

print("\nBest Sales Channel")

print(df.groupby("Sales_Channel")["Revenue"].sum().sort_values(ascending=False).head(1))
