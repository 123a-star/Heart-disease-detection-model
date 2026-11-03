# ❤️ Heart Disease Detection System

An AI-powered Heart Disease Detection System built using Machine Learning, FastAPI, Streamlit, and SQLite. The application analyzes patient health parameters and predicts the presence or absence of heart disease using a trained Logistic Regression model.

## 📌 Project Overview

The Heart Disease Detection System is a machine learning-based web application designed to predict heart disease through 13 clinical and medical attributes.

The project uses the Cleveland subset of the UCI Heart Disease Dataset and performs binary classification:

- **0 – No Heart Disease**
- **1 – Heart Disease**

The application provides a user-friendly interface for entering patient information, generating predictions, and viewing previously saved prediction records.

## ✨ Key Features

- Machine Learning-based heart disease prediction.
- Binary classification using Logistic Regression.
- Comparison of multiple machine learning algorithms.
- Data preprocessing and exploratory data analysis.
- 5-Fold Stratified Cross Validation.
- FastAPI-based REST API.
- Interactive Streamlit frontend.
- SQLite database integration.
- Automatic storage of prediction history.
- Prediction probability estimation.
- Swagger UI for API testing.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | SQLite |
| ORM | SQLAlchemy |
| Model Serialization | Joblib |
| API Testing | Swagger UI |

## 🧠 Machine Learning

The project compares five classification algorithms:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. K-Nearest Neighbors (KNN)
5. Support Vector Machine (SVM)

Logistic Regression was selected as the final model based on its overall cross-validation performance.

### Cross-Validation Results

| Algorithm | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 82.64% | 84.41% | 76.52% | 80.07% | 89.60% |
| SVM | 82.23% | 84.57% | 75.61% | 79.30% | 88.32% |
| KNN | 82.23% | 81.81% | 79.21% | 80.28% | 88.24% |
| Random Forest | 81.39% | 82.95% | 75.57% | 78.67% | 88.41% |
| Decision Tree | 69.81% | 67.05% | 68.42% | 67.44% | 69.67% |

*Results are based on 5-fold stratified cross-validation on the training split.*

## 📂 Project Structure

```text
heart_d/
│
├── backend/
│   ├── main.py
│   ├── schemas.py
│   ├── routes/
│   │   └── prediction.py
│   └── services/
│       └── prediction_service.py
│
├── database/
│   └── db.py
│
├── dataset/
│   └── heart_disease.csv
│
├── frontend/
│   ├── assets/
│   │   └── heart_hero.jpg
│   └── app.py
│
├── ml/
│   ├── models/
│   │   └── heart_disease_model.pkl
│   ├── eda_plots/
│   ├── eda.py
│   ├── preprocess.py
│   ├── train.py
│   ├── cross_validation.py
│   └── final_model.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd heart_d
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

Activate it on Windows PowerShell:

```powershell
.\myenv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start the FastAPI Backend

Open a terminal in the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the Streamlit Frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

Frontend application:

```text
http://localhost:8501
```

**Important:** Start the FastAPI backend before using the Streamlit frontend.

## 🔄 Application Workflow

1. User enters patient health parameters through the Streamlit interface.
2. Streamlit sends the input data to the FastAPI backend.
3. FastAPI validates the input using Pydantic schemas.
4. The trained Logistic Regression pipeline generates a prediction.
5. The API returns the prediction and estimated disease probability.
6. Patient input and prediction results are stored in SQLite.
7. Users can view saved records through the Prediction History section.

## 📊 Dataset

The project uses the Cleveland subset of the UCI Heart Disease Dataset.

Source: [UCI Machine Learning Repository – Heart Disease Dataset](https://archive.ics.uci.edu/dataset/45/heart+disease)

The original target values are converted into binary classes:

- `0` represents no heart disease.
- Values `1–4` represent the presence of heart disease and are mapped to `1`.

## 🚀 Future Enhancements

- User authentication and role-based access.
- Advanced prediction history filtering.
- Model performance monitoring.
- Improved model validation on larger datasets.
- Deployment on a cloud platform.

## ⚠️ Disclaimer

This project is developed for educational and academic purposes only. Its predictions are machine learning estimates and are not clinically validated. It must not be used as a substitute for professional medical advice, diagnosis, or treatment.

## 👨‍💻 Author

**Saurabh Tripathi**

Machine Learning | Artificial Intelligence | Python Development