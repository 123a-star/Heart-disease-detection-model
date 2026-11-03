
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/heart_disease.csv")

# Create output directory
os.makedirs("ml/eda_plots", exist_ok=True)

sns.set_theme(style="whitegrid")

print("=" * 50)
print("HEART DISEASE DATASET - EDA")
print("=" * 50)

# 1. Dataset shape
print("\nDataset Shape:")
print(df.shape)

# 2. Dataset information
print("\nDataset Information:")
df.info()

# 3. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 4. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 6. Target distribution
target = "num"

print("\nTarget Distribution:")
print(df[target].value_counts(dropna=False))

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x=target)
plt.title("Heart Disease Target Distribution")
plt.savefig("ml/eda_plots/target_distribution.png")
plt.close()

# 7. Numerical feature distributions
df.hist(figsize=(16, 12), bins=20)
plt.suptitle("Feature Distributions")
plt.tight_layout()
plt.savefig("ml/eda_plots/feature_distributions.png")
plt.close()

# 8. Correlation heatmap
plt.figure(figsize=(14, 10))
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig("ml/eda_plots/correlation_heatmap.png")
plt.close()

print("\nEDA completed successfully!")
print("Plots saved inside ml/eda_plots/")
