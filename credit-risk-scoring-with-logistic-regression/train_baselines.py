"""Train Ridge and logistic-regression baselines for the credit-risk task."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, RidgeClassifier
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data.csv"
ARTIFACT_DIR = ROOT / "artifacts"


def add_readable_time_features(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    if "DAYS_BIRTH" in frame:
        frame["AGE_YEARS"] = -pd.to_numeric(frame["DAYS_BIRTH"], errors="coerce") / 365.25
        frame.drop(columns=["DAYS_BIRTH"], inplace=True)
    if "DAYS_EMPLOYED" in frame:
        employed = pd.to_numeric(frame["DAYS_EMPLOYED"], errors="coerce")
        frame["EMPLOYMENT_UNKNOWN"] = (employed == 365243).astype("int8")
        frame["EMPLOYMENT_YEARS"] = employed.replace(365243, np.nan).mul(-1).div(365.25)
        frame.drop(columns=["DAYS_EMPLOYED"], inplace=True)
    return frame


def build_pipeline(model: object, x: pd.DataFrame) -> Pipeline:
    numeric = x.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical = [column for column in x.columns if column not in numeric]
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numeric",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="median", add_indicator=True)),
                        ("scaler", StandardScaler()),
                    ]
                ),
                numeric,
            ),
            (
                "categorical",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("onehot", OneHotEncoder(handle_unknown="ignore", min_frequency=10)),
                    ]
                ),
                categorical,
            ),
        ],
        remainder="drop",
    )
    return Pipeline([("preprocess", preprocessor), ("model", model)])


def main() -> None:
    data = pd.read_csv(DATA_PATH)
    target = pd.to_numeric(data["TARGET"], errors="coerce")
    labeled = data.loc[target.notna()].copy()
    labeled["TARGET"] = target.loc[target.notna()].astype("int8")

    drop_columns = [
        "TARGET",
        "SK_ID_CURR",
        "pd_old_model",
        "APPLICATION_DECISION",
        "TIME",
    ]
    x = add_readable_time_features(labeled.drop(columns=drop_columns, errors="ignore"))
    x = x.replace([np.inf, -np.inf], np.nan)
    y = labeled["TARGET"]

    x_train, x_valid, y_train, y_valid = train_test_split(
        x,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    models = {
        "ridge_classifier": RidgeClassifier(class_weight="balanced", alpha=1.0),
        "logistic_regression": LogisticRegression(
            class_weight="balanced",
            solver="liblinear",
            max_iter=300,
            C=1.0,
        ),
    }

    ARTIFACT_DIR.mkdir(exist_ok=True)
    report = {
        "n_labeled": int(len(labeled)),
        "n_default": int(y.sum()),
        "default_rate": float(y.mean()),
        "n_features_before_encoding": int(x.shape[1]),
        "models": {},
    }

    for name, estimator in models.items():
        pipeline = build_pipeline(estimator, x_train)
        pipeline.fit(x_train, y_train)
        if hasattr(pipeline, "predict_proba"):
            score = pipeline.predict_proba(x_valid)[:, 1]
        else:
            score = pipeline.decision_function(x_valid)
        prediction = (score >= 0.0).astype("int8") if name.startswith("ridge") else (score >= 0.5).astype("int8")
        report["models"][name] = {
            "roc_auc": float(roc_auc_score(y_valid, score)),
            "average_precision": float(average_precision_score(y_valid, score)),
            "balanced_accuracy": float(balanced_accuracy_score(y_valid, prediction)),
            "confusion_matrix": confusion_matrix(y_valid, prediction).tolist(),
        }
        joblib.dump(pipeline, ARTIFACT_DIR / f"{name}.joblib")

    pd.Series(report).to_json(ARTIFACT_DIR / "baseline_report.json", indent=2)
    print(pd.DataFrame(report["models"]).T.to_string())
    print(f"\nLabeled rows: {report['n_labeled']:,}; defaults: {report['n_default']:,} ({report['default_rate']:.2%})")
    print(f"Artifacts saved in: {ARTIFACT_DIR}")


if __name__ == "__main__":
    main()
