from __future__ import annotations

import json

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.config import MODEL_METADATA_PATH, MODEL_PATH, PROCESSED_EMPLOYEE_DATA
from src.data.feature_engineering import CATEGORICAL_FEATURES, ID_COLUMNS, RISK_TARGET, TARGET, load_employee_data


def train_satisfaction_model():
    df = load_employee_data(PROCESSED_EMPLOYEE_DATA)
    feature_columns = [c for c in df.columns if c not in [TARGET, RISK_TARGET, *ID_COLUMNS]]
    numeric_features = [c for c in feature_columns if c not in CATEGORICAL_FEATURES]

    X = df[feature_columns]
    y = df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_features),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ]
    )
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regressor", RandomForestRegressor(n_estimators=220, min_samples_leaf=3, random_state=42)),
        ]
    )
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    metrics = {"mae": round(mean_absolute_error(y_test, preds), 3), "r2": round(r2_score(y_test, preds), 3)}

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"pipeline": model, "feature_columns": feature_columns}, MODEL_PATH)
    MODEL_METADATA_PATH.write_text(json.dumps({"metrics": metrics, "feature_columns": feature_columns}, indent=2))
    return metrics


if __name__ == "__main__":
    print(train_satisfaction_model())
