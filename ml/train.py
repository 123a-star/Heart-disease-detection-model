
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("dataset/heart_disease.csv")

# Binary target
df["target"] = (df["num"] > 0).astype(int)

# Input features
features = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal"
]

X = df[features]
y = df["target"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Define algorithms
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ),
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "SVM": SVC()
}

results = []

# Train and evaluate models
for name, model in models.items():

    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("scaler", StandardScaler()),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    results.append({
        "Algorithm": name,
        "Accuracy": round(accuracy * 100, 2)
    })

    print("\n" + "=" * 45)
    print(name)
    print("=" * 45)

    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        target_names=["No Disease", "Disease"],
        zero_division=0
    ))

# Compare all models
results_df = pd.DataFrame(results)

print("\n\nMODEL COMPARISON")
print(results_df.sort_values(
    by="Accuracy",
    ascending=False
).to_string(index=False))

from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import joblib
import os

# Train final Random Forest pipeline
rf_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("scaler", StandardScaler()),
    ("model", RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ))
])

rf_pipeline.fit(X_train, y_train)

# Predictions
rf_predictions = rf_pipeline.predict(X_test)

# Confusion Matrix
cm = confusion_matrix(y_test, rf_predictions)

print("\nRandom Forest Confusion Matrix:")
print(cm)

# Plot
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["No Disease", "Disease"]
)

disp.plot(cmap="Blues")
plt.title("Random Forest Confusion Matrix")
plt.tight_layout()

os.makedirs("ml/eda_plots", exist_ok=True)
plt.savefig("ml/eda_plots/confusion_matrix.png")
plt.close()

# Save trained model
os.makedirs("ml/models", exist_ok=True)
joblib.dump(rf_pipeline, "ml/models/heart_disease_model.pkl")

print("\nModel saved successfully!")
