
import pandas as pd
from ucimlrepo import fetch_ucirepo

print("Downloading Heart Disease Dataset...")

# Fetch UCI Heart Disease dataset
heart_disease = fetch_ucirepo(id=45)

# Extract features and target
X = heart_disease.data.features
y = heart_disease.data.targets

# Combine features and target
df = pd.concat([X, y], axis=1)

# Save dataset
df.to_csv("dataset/heart_disease.csv", index=False)

print("\nDataset downloaded successfully!")
print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFirst 5 Records:")
print(df.head())
