import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/netflix_titles.csv")

print("Shape of Dataset:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFirst 5 Rows:")
print(df.head())