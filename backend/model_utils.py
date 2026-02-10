import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

MODEL_PATH = "models/model.pkl"

FEATURES = [
    "Age",
    "Gender",
    "MaritalStatus",
    "Education",
    "EducationField",
    "DistanceFromHome",
    "JobRole",
    "JobLevel",
    "Department",
    "BusinessTravel",
    "MonthlyIncome",
    "PercentSalaryHike",
    "StockOptionLevel",
    "TotalWorkingYears",
    "YearsAtCompany",
    "YearsInCurrentRole",
    "YearsWithCurrManager",
    "JobSatisfaction",
    "EnvironmentSatisfaction",
    "WorkLifeBalance",
    "OverTime"
]


def preprocess_data(df):
    df = df.copy()

    if "Attrition" in df.columns:
        df["Attrition"] = df["Attrition"].map({"Yes": 1, "No": 0})

    required_cols = FEATURES.copy()
    if "Attrition" in df.columns:
        required_cols.append("Attrition")

    df = df[required_cols]

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = LabelEncoder().fit_transform(df[col])

    return df


def train_model(df):
    df = preprocess_data(df)

    X = df[FEATURES]
    y = df["Attrition"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=10,
        class_weight="balanced",
        random_state=42
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    os.makedirs("models", exist_ok=True)
    pickle.dump((model, FEATURES), open(MODEL_PATH, "wb"))

    return acc


def test_model(df):
    if not os.path.exists(MODEL_PATH):
        return None

    model, FEATURES = pickle.load(open(MODEL_PATH, "rb"))

    df = preprocess_data(df)

    X = df[FEATURES]
    y = df["Attrition"]

    preds = model.predict(X)
    acc = accuracy_score(y, preds)

    return acc


def predict_single(data_dict):
    if not os.path.exists(MODEL_PATH):
        return None

    model, FEATURES = pickle.load(open(MODEL_PATH, "rb"))

    df = pd.DataFrame([data_dict])

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].astype("category").cat.codes

    for col in FEATURES:
        if col not in df.columns:
            df[col] = 0

    df = df[FEATURES]

    pred = model.predict(df)[0]
    return int(pred)
