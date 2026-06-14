import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv(
    r"C:\Users\HariH\intern\employee.csv"
)

# Remove extra spaces
df.columns = df.columns.str.strip()

# ==========================
# BASIC ANALYSIS
# ==========================

print("\nFIRST 5 ROWS")
print(df.head())

print("\nLAST 5 ROWS")
print(df.tail())

print("\nDATASET INFO")
print(df.info())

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
# SALARY ANALYSIS
# ==========================

print("\nTOTAL SALARY")

print(df["Salary"].sum())

print("\nAVERAGE SALARY")

print(df["Salary"].mean())

print("\nMAX SALARY")

print(df["Salary"].max())

print("\nMIN SALARY")

print(df["Salary"].min())

print("\nMEDIAN SALARY")

print(df["Salary"].median())

# ==========================
# EXPERIENCE ANALYSIS
# ==========================

print("\nAVERAGE EXPERIENCE")

print(df["Experience"].mean())

print("\nMAX EXPERIENCE")

print(df["Experience"].max())

# ==========================
# DEPARTMENT ANALYSIS
# ==========================

dept_salary = (
    df.groupby("Department")
    ["Salary"]
    .mean()
)

print("\nDEPARTMENT AVERAGE SALARY")

print(dept_salary)

dept_count = (
    df["Department"]
    .value_counts()
)

print("\nEMPLOYEE COUNT")

print(dept_count)

# ==========================
# PERFORMANCE ANALYSIS
# ==========================

performance = (
    df["Performance"]
    .value_counts()
)

print("\nPERFORMANCE")

print(performance)

# ==========================
# CITY ANALYSIS
# ==========================

city = (
    df["City"]
    .value_counts()
)

print("\nCITY COUNT")

print(city)

# ==========================
# TOP EMPLOYEE
# ==========================

print("\nTOP SALARY")

print(
df.sort_values(
by="Salary",
ascending=False
).head(1)
)

# ==========================
# NUMPY ANALYSIS
# ==========================

salary = np.array(
df["Salary"]
)

print("\nNUMPY SUM")

print(np.sum(salary))

print("\nNUMPY MEAN")

print(np.mean(salary))

print("\nNUMPY MAX")

print(np.max(salary))

print("\nNUMPY MIN")

print(np.min(salary))

print("\nNUMPY STD")

print(np.std(salary))

print("\nNUMPY VARIANCE")

print(np.var(salary))

# ==========================
# GRAPH 1
# DEPARTMENT SALARY
# ==========================

plt.figure(
figsize=(10,5)
)

dept_salary.plot(
kind="bar"
)

plt.title(
"Department Average Salary"
)

plt.xlabel(
"Department"
)

plt.ylabel(
"Salary"
)

plt.xticks(
rotation=45
)

plt.show()

# ==========================
# GRAPH 2
# PERFORMANCE
# ==========================

plt.figure(
figsize=(8,8)
)

performance.plot(
kind="pie",
autopct="%1.1f%%"
)

plt.title(
"Performance Distribution"
)

plt.ylabel(
""
)

plt.show()

# ==========================
# GRAPH 3
# EXPERIENCE VS SALARY
# ==========================

plt.figure(
figsize=(8,5)
)

plt.scatter(
df["Experience"],
df["Salary"]
)

plt.title(
"Experience vs Salary"
)

plt.xlabel(
"Experience"
)

plt.ylabel(
"Salary"
)

plt.show()

# ==========================
# GRAPH 4
# CITY EMPLOYEES
# ==========================

plt.figure(
figsize=(8,5)
)

city.plot(
kind="bar"
)

plt.title(
"Employee Count by City"
)

plt.xlabel(
"City"
)

plt.ylabel(
"Employees"
)

plt.show()

# ==========================
# GRAPH 5
# SALARY DISTRIBUTION
# ==========================

plt.figure(
figsize=(8,5)
)

plt.hist(
df["Salary"],
bins=8
)

plt.title(
"Salary Distribution"
)

plt.xlabel(
"Salary"
)

plt.ylabel(
"Frequency"
)

plt.show()

print("\nEMPLOYEE ANALYSIS COMPLETED")
