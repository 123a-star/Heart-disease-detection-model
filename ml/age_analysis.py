
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/heart_disease.csv")

# Convert target into binary classification
df["target"] = (df["num"] > 0).astype(int)

# Create output folder
os.makedirs("ml/eda_plots", exist_ok=True)

sns.set_theme(style="whitegrid")

# Age distribution
plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="age", bins=20, kde=True)

plt.title("Age Distribution of Patients")
plt.xlabel("Age")
plt.ylabel("Number of Patients")

plt.tight_layout()
plt.savefig("ml/eda_plots/age_distribution.png")
plt.close()

# Age comparison by heart disease
plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="target",
    y="age"
)

plt.title("Age Comparison: Healthy vs Heart Disease")
plt.xlabel("0 = No Disease, 1 = Disease")
plt.ylabel("Age")

plt.tight_layout()
plt.savefig("ml/eda_plots/age_comparison.png")
plt.close()

print("Average age:", df["age"].mean())
print("\nAverage age by target:")
print(df.groupby("target")["age"].mean())

print("\nAge analysis completed!")
print("Graphs saved in ml/eda_plots/")
