
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/heart_disease.csv")

# Binary target conversion
df["target"] = (df["num"] > 0).astype(int)

# Convert gender labels
df["Gender"] = df["sex"].map({
    0: "Female",
    1: "Male"
})

os.makedirs("ml/eda_plots", exist_ok=True)
sns.set_theme(style="whitegrid")

# 1. Gender distribution
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Gender")

plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Patients")

plt.tight_layout()
plt.savefig("ml/eda_plots/gender_distribution.png")
plt.close()

# 2. Gender vs Heart Disease
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Gender",
    hue="target"
)

plt.title("Gender vs Heart Disease")
plt.xlabel("Gender")
plt.ylabel("Number of Patients")
plt.legend(
    title="Heart Disease",
    labels=["No Disease", "Disease"]
)

plt.tight_layout()
plt.savefig("ml/eda_plots/gender_vs_disease.png")
plt.close()

# 3. Disease percentage by gender
percentage = (
    df.groupby("Gender")["target"]
    .mean() * 100
)

print("\nGender-wise Heart Disease Percentage:")
print(percentage.round(2))

print("\nGender-wise Patient Count:")
print(df["Gender"].value_counts())

print("\nGender analysis completed!")
print("Graphs saved in ml/eda_plots/")
