from sklearn.metrics import mean_absolute_error
import numpy as np
import pandas as pd

df = pd.read_csv(r"C:\Users\Surya\OneDrive\Desktop\Messy_data\used_cars_messy.csv")

# Ensure clean target
df["selling_price"] = pd.to_numeric(df["selling_price"], errors="coerce")
df = df.dropna(subset=["selling_price"])

# Actual values
y_true = df["selling_price"]

# Baseline prediction
mean_price = y_true.mean()
y_pred = np.full(len(y_true), mean_price)

# MAE
mae = mean_absolute_error(y_true, y_pred)

print("Baseline MAE:", mae)