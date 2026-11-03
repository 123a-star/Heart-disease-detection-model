
import pandas as pd
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


# Load dataset
df = pd.read_csv("dataset/heart_disease.csv")

# Convert original target into binary
df["target"] = (df["num"] > 0).astype(int)

# Handle missing values
for column in ["ca", "thal"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Select input features
features = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal"
]

# Separate features and target
X = df[features]
y = df["target"]

print("Feature Matrix (X) Shape:", X.shape)
print("Target (y) Shape:", y.shape)

print("\nInput Features:")
print(X.head())

print("\nTarget Values:")
print(y.head())

print("\nTarget Distribution:")
print(y.value_counts())

print("\nFeature selection and separation completed!")
# Load dataset
df = pd.read_csv("dataset/heart_disease.csv")

# Binary target
df["target"] = (df["num"] > 0).astype(int)

# Handle missing values
for column in ["ca", "thal"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Select features
features = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal"
]

X = df[features]
y = df["target"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Features:", X_train.shape)
print("Testing Features:", X_test.shape)

print("\nTraining Target:", y_train.shape)
print("Testing Target:", y_test.shape)

print("\nTraining Class Distribution:")
print(y_train.value_counts())

print("\nTesting Class Distribution:")
print(y_test.value_counts())

print("\nTrain-Test Split Completed!")


# Initialize scaler
scaler = StandardScaler()

# Fit and transform training data
X_train_scaled = scaler.fit_transform(X_train)

# Transform testing data
X_test_scaled = scaler.transform(X_test)

print("\nTraining Data After Scaling:")
print(X_train_scaled[:5])

print("\nTesting Data After Scaling:")
print(X_test_scaled[:5])

print("\nScaled Training Shape:", X_train_scaled.shape)
print("Scaled Testing Shape:", X_test_scaled.shape)

print("\nFeature Scaling Completed!")


