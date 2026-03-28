"""
ml_model.py

Lightweight ML Model for:
- Fraud Detection (classification)
- Risk Scoring (regression)
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor


# =========================================================
# 📊 LOAD DATA
# =========================================================

import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(BASE_DIR, "data", "dataset_10000.csv")

df = pd.read_csv(file_path)

# Features
FEATURES = ["rainfall", "aqi", "temperature", "flood_risk", "zone_risk", "curfew"]

X = df[FEATURES]


# =========================================================
# 🧠 SIMULATE LABELS (for demo)
# =========================================================

# Fraud label (simple rule-based simulation)
df["fraud_label"] = ((df["rainfall"] > 90) & (df["aqi"] > 400)).astype(int)

# Risk target (use flood_risk as proxy)
y_risk = df["flood_risk"]
y_fraud = df["fraud_label"]


# =========================================================
# 🤖 TRAIN MODELS
# =========================================================

fraud_model = RandomForestClassifier(n_estimators=50)
risk_model = RandomForestRegressor(n_estimators=50)

fraud_model.fit(X, y_fraud)
risk_model.fit(X, y_risk)


# =========================================================
# 🚀 PREDICTION FUNCTION
# =========================================================

def predict_ml(data: dict):

    input_df = pd.DataFrame([{
        "rainfall": data["rainfall"],
        "aqi": data["aqi"],
        "temperature": data["temperature"],
        "flood_risk": data["flood_risk"],
        "zone_risk": data.get("zone_risk", 0.5),
        "curfew": data["curfew"]
    }])

    fraud_prob = fraud_model.predict_proba(input_df)[0][1]
    risk_score = risk_model.predict(input_df)[0]

    return {
        "fraud_probability": float(fraud_prob),
        "risk_score": float(risk_score)
    }