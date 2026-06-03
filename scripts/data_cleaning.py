import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/netflix_titles.csv")

print("Original Shape:", df.shape)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(
    df['date_added'],
    errors='coerce'
)

# Fill missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Unknown')
df['duration'] = df['duration'].fillna('Unknown')

# Save cleaned dataset
df.to_csv(
    "data/processed/netflix_cleaned.csv",
    index=False
)

print("Cleaned Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())