
import pandas as pd

# Load dataset
df = pd.read_csv("your_file.csv")

# Inspect the dataset
print(df.head())        # first few rows
print(df.info())        # Check column types and missing values
print(df.describe())    # Summary statistics for numeric columns

# Handle missing values(fill missing numbers with the median)
df["NumericColumn"] = df["NumericColumn"].fillna(df["NumericColumn"].median())
df["TextColumn"] = df["TextColumn"].fillna("Unknown") #fill missing text with "Unknown"

# Standardize text formatting
df["TextColumn"] = df["TextColumn"].str.strip().str.lower()# Make text lowercase and remove extra spaces

# Convert data types
df["NumericColumn"] = pd.to_numeric(df["NumericColumn"], errors="coerce")# Convert numeric columns to numbers

# Convert date columns to proper datetime format
df["DateColumn"] = pd.to_datetime(df["DateColumn"], errors="coerce")

# Remove duplicates
df = df.drop_duplicates()

# Save the cleaned dataset
df.to_csv("cleaned_file.csv", index=False)
print(df.head())
