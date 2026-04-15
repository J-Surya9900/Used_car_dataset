import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\Surya\OneDrive\Desktop\Messy_data\used_cars_messy.csv")


# -----------------------------
# 1. Drop rows where target is null
# -----------------------------
df = df.dropna(subset=["selling_price"])

# -----------------------------
# 2. Handle missing values (numeric columns)
# -----------------------------
num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# -----------------------------
# 3. Clean brand column
# -----------------------------
df["brand"] = df["brand"].str.strip().str.lower()

# -----------------------------
# 4. Clean mileage column (extract numeric)
# -----------------------------
df["mileage"] = df["mileage"].astype(str).str.extract(r'(\d+\.?\d*)')
df["mileage"] = df["mileage"].astype(float)

# Fill missing mileage after extraction
df["mileage"] = df["mileage"].fillna(df["mileage"].median())

# -----------------------------
# 5. Remove duplicates
# -----------------------------
df = df.drop_duplicates()

print("Cleaned shape:", df.shape)