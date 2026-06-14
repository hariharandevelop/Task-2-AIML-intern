import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv(
    r"C:\Users\HariH\intern\ecommerce.csv"
)

# Remove spaces
df.columns = df.columns.str.strip()

# ==========================
# BASIC ANALYSIS
# ==========================

print("\nFIRST 5 ROWS")
print(df.head())

print("\nLAST 5 ROWS")
print(df.tail())

print("\nINFO")
df.info()

print("\nSHAPE")
print(df.shape)

print("\nCOLUMNS")
print(df.columns)

print("\nDATA TYPES")
print(df.dtypes)

print("\nNULL VALUES")
print(df.isnull().sum())

print("\nSTATISTICS")
print(df.describe())

# ==========================
# REVENUE ANALYSIS
# ==========================

print("\nTOTAL REVENUE")
print(df["Revenue"].sum())

print("\nAVERAGE REVENUE")
print(df["Revenue"].mean())

print("\nMAX REVENUE")
print(df["Revenue"].max())

print("\nMIN REVENUE")
print(df["Revenue"].min())

# ==========================
# PRODUCT ANALYSIS
# ==========================

product = (
    df.groupby("Product")
    ["Revenue"]
    .sum()
)

print("\nPRODUCT REVENUE")
print(product)

# ==========================
# CATEGORY ANALYSIS
# ==========================

category = (
    df.groupby("Category")
    ["Revenue"]
    .sum()
)

print("\nCATEGORY REVENUE")
print(category)

# ==========================
# CITY ANALYSIS
# ==========================

city = (
    df.groupby("Customer_City")
    ["Revenue"]
    .sum()
)

print("\nCITY REVENUE")
print(city)

# ==========================
# PAYMENT ANALYSIS
# ==========================

payment = (
    df["Payment_Method"]
    .value_counts()
)

print("\nPAYMENT COUNT")
print(payment)

# ==========================
# TOP PRODUCT
# ==========================

print("\nTOP REVENUE PRODUCT")

top = (
    df.sort_values(
        by="Revenue",
        ascending=False
    )
    .head(1)
)

print(top)

# ==========================
# NUMPY ANALYSIS
# ==========================

revenue = np.array(
    df["Revenue"]
)

print("\nNUMPY SUM")
print(np.sum(revenue))

print("\nNUMPY MEAN")
print(np.mean(revenue))

print("\nNUMPY MAX")
print(np.max(revenue))

print("\nNUMPY MIN")
print(np.min(revenue))

print("\nNUMPY STD")
print(np.std(revenue))

print("\nNUMPY VARIANCE")
print(np.var(revenue))

# ==========================
# BAR GRAPH 1
# PRODUCT REVENUE
# ==========================

plt.figure(figsize=(12, 5))

product.plot(
    kind="bar"
)

plt.title("Product Revenue")

plt.xlabel("Product")

plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.show()

# ==========================
# BAR GRAPH 2
# CATEGORY REVENUE
# ==========================

plt.figure(figsize=(8, 5))

category.plot(
    kind="bar"
)

plt.title("Category Revenue")

plt.xlabel("Category")

plt.ylabel("Revenue")

plt.show()

# ==========================
# BAR GRAPH 3
# CITY REVENUE
# ==========================

plt.figure(figsize=(8, 5))

city.plot(
    kind="bar"
)

plt.title("City Revenue")

plt.xlabel("City")

plt.ylabel("Revenue")

plt.show()

# ==========================
# BAR GRAPH 4
# PAYMENT METHODS
# ==========================

plt.figure(figsize=(8, 5))

payment.plot(
    kind="bar"
)

plt.title("Payment Methods")

plt.xlabel("Method")

plt.ylabel("Orders")

plt.show()

# ==========================
# BAR GRAPH 5
# CATEGORY COUNT
# ==========================

category_count = (
    df["Category"]
    .value_counts()
)

plt.figure(figsize=(8, 5))

category_count.plot(
    kind="bar"
)

plt.title("Category Count")

plt.xlabel("Category")

plt.ylabel("Orders")

plt.show()

print("\nECOMMERCE ANALYSIS COMPLETED")
