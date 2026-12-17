"""Tune, fit and score the final logistic-regression baseline."""

from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data.csv"
SCORE_PATH = ROOT / "data_to_score.csv"
ARTIFACT_DIR = ROOT / "artifacts"


def prepare_features(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    if "DAYS_BIRTH" in frame.columns:
        frame["AGE_YEARS"] = -pd.to_numeric(frame["DAYS_BIRTH"], errors="coerce") / 365.25
        frame = frame.drop(columns=["DAYS_BIRTH"])
    if "DAYS_EMPLOYED" in frame.columns:
        employed = pd.to_numeric(frame["DAYS_EMPLOYED"], errors="coerce")
        frame["EMPLOYMENT_UNKNOWN"] = (employed == 365243).astype("int8")
        frame["EMPLOYMENT_YEARS"] = employed.replace(365243, np.nan).mul(-1).div(365.25)
        frame = frame.drop(columns=["DAYS_EMPLOYED"])
    return frame.replace([np.inf, -np.inf], np.nan)


def make_preprocessor(x: pd.DataFrame) -> ColumnTransformer:
    numeric = x.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical = [column for column in x.columns if column not in numeric]
    return ColumnTransformer(
        transformers=[
            (
                "numeric",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="median", add_indicator=True)),
                    ("scaler", StandardScaler()),
                ]),
                numeric,
            ),
            (
                "categorical",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("onehot", OneHotEncoder(handle_unknown="ignore", min_frequency=10)),
                ]),
                categorical,
            ),
        ],
        remainder="drop",
    )


def main() -> None:
    train = pd.read_csv(DATA_PATH)
    score = pd.read_csv(SCORE_PATH)
    target = pd.to_numeric(train["TARGET"], errors="coerce")
    labeled = train.loc[target.notna()].copy()
    labeled["TARGET"] = target.loc[target.notna()].astype("int8")

    excluded = ["TARGET", "SK_ID_CURR", "pd_old_model", "APPLICATION_DECISION", "TIME"]
    x = prepare_features(labeled.drop(columns=excluded, errors="ignore"))
    y = labeled["TARGET"]
    x_train, x_valid, y_train, y_valid = train_test_split(
        x, y, test_size=0.20, random_state=42, stratify=y
    )

    preprocessor = make_preprocessor(x_train)
    x_train_encoded = preprocessor.fit_transform(x_train)
    x_valid_encoded = preprocessor.transform(x_valid)

    tuning = []
    for c_value in (0.1, 1.0):
        model = LogisticRegression(
            class_weight="balanced", solver="lbfgs", max_iter=100, C=c_value
        )
        model.fit(x_train_encoded, y_train)
        score_valid = model.predict_proba(x_valid_encoded)[:, 1]
        tuning.append({
            "C": c_value,
            "roc_auc": float(roc_auc_score(y_valid, score_valid)),
            "average_precision": float(average_precision_score(y_valid, score_valid)),
        })

    best = max(tuning, key=lambda row: row["roc_auc"])
    final_preprocessor = make_preprocessor(x)
    x_encoded = final_preprocessor.fit_transform(x)
    final_model = LogisticRegression(
        class_weight="balanced", solver="lbfgs", max_iter=300, C=best["C"]
    )
    final_model.fit(x_encoded, y)

    score_features = prepare_features(score.drop(columns=excluded, errors="ignore"))
    score_features = score_features.reindex(columns=x.columns, fill_value=np.nan)
    score_encoded = final_preprocessor.transform(score_features)
    predictions = final_model.predict_proba(score_encoded)[:, 1]

    submission = pd.DataFrame({"SK_ID_CURR": score["SK_ID_CURR"], "TARGET": predictions})
    ARTIFACT_DIR.mkdir(exist_ok=True)
    submission.to_csv(ARTIFACT_DIR / "submission_logistic.csv", index=False)
    joblib.dump(
        Pipeline([("preprocess", final_preprocessor), ("model", final_model)]),
        ARTIFACT_DIR / "logistic_regression_final.joblib",
    )
    report = {
        "split": "80% train / 20% validation, stratified, random_state=42",
        "n_labeled": int(len(labeled)),
        "n_scored": int(len(score)),
        "best_C_by_roc_auc": best["C"],
        "validation_tuning": tuning,
        "prediction_min": float(predictions.min()),
        "prediction_max": float(predictions.max()),
        "prediction_mean": float(predictions.mean()),
    }
    (ARTIFACT_DIR / "final_logistic_report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    print(pd.DataFrame(tuning).to_string(index=False))
    print(f"\nBest C by ROC-AUC: {best['C']}")
    print(f"Saved {len(submission):,} predictions to {ARTIFACT_DIR / 'submission_logistic.csv'}")


if __name__ == "__main__":
    main()
