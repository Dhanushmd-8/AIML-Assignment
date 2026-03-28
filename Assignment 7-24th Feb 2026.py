import pandas as pd

# Load dataset (example: CSV file)
df = pd.read_csv("data.csv")

# 1. Display top rows
print("Top 5 rows:")
print(df.head())

# 2. Find column with highest average value (numeric columns only)
numeric_cols = df.select_dtypes(include='number')
highest_col = numeric_cols.mean().idxmax()

print("\nColumn with highest average value:", highest_col)

# 3. Count missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# 4. Basic dataset info
print("\nDataset Info:")
print(df.info())

# 5. Insights
print("\n--- Insights ---")

# Insight 1: Total rows and columns
print("Total rows:", df.shape[0], ", Total columns:", df.shape[1])

# Insight 2: Column with highest average
print("Highest average column:", highest_col)

# Insight 3: Column with most missing values
most_missing = df.isnull().sum().idxmax()
print("Most missing values column:", most_missing)

# Insight 4: Maximum value in dataset
max_value = numeric_cols.max().max()
print("Maximum value in dataset:", max_value)

# Insight 5: Minimum value in dataset
min_value = numeric_cols.min().min()
print("Minimum value in dataset:", min_value)