"""Leakage-safe 5-fold CV for the current enhanced logistic baseline."""

from pathlib import Path
import json
import time

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, SplineTransformer, StandardScaler

ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"


def engineer(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    for column in frame.select_dtypes(exclude=["number", "bool"]).columns:
        if column not in {"NAME_CONTRACT_TYPE", "CODE_GENDER", "FLAG_OWN_CAR", "FLAG_OWN_REALTY"}:
            converted = pd.to_numeric(frame[column], errors="coerce")
            if converted.notna().mean() > 0.95:
                frame[column] = converted
    if "DAYS_BIRTH" in frame:
        frame["AGE_YEARS"] = -pd.to_numeric(frame["DAYS_BIRTH"], errors="coerce") / 365.25
        frame = frame.drop(columns=["DAYS_BIRTH"])
    if "DAYS_EMPLOYED" in frame:
        employed = pd.to_numeric(frame["DAYS_EMPLOYED"], errors="coerce")
        frame["EMPLOYMENT_UNKNOWN"] = (employed == 365243).astype("int8")
        frame["EMPLOYMENT_YEARS"] = employed.replace(365243, np.nan).mul(-1).div(365.25)
        frame = frame.drop(columns=["DAYS_EMPLOYED"])

    def ratio(numerator: str, denominator: str, name: str) -> None:
        if numerator in frame and denominator in frame:
            den = pd.to_numeric(frame[denominator], errors="coerce").replace(0, np.nan)
            frame[name] = pd.to_numeric(frame[numerator], errors="coerce") / den

    ratio("AMT_CREDIT", "AMT_INCOME_TOTAL", "CREDIT_INCOME_RATIO")
    ratio("AMT_ANNUITY", "AMT_INCOME_TOTAL", "ANNUITY_INCOME_RATIO")
    ratio("AMT_GOODS_PRICE", "AMT_INCOME_TOTAL", "GOODS_INCOME_RATIO")
    ratio("AMT_CREDIT", "AMT_ANNUITY", "CREDIT_ANNUITY_RATIO")
    ext = [c for c in ("EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3") if c in frame]
    if ext:
        frame["EXT_SOURCE_MEAN"] = frame[ext].mean(axis=1)
        frame["EXT_SOURCE_MIN"] = frame[ext].min(axis=1)
        frame["EXT_SOURCE_MAX"] = frame[ext].max(axis=1)
    frame["MISSING_COUNT"] = frame.isna().sum(axis=1)
    return frame.replace([np.inf, -np.inf], np.nan)


def make_pipeline(x: pd.DataFrame) -> Pipeline:
    numeric = x.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical = [c for c in x.columns if c not in numeric]
    spline_cols = [c for c in [
        "AGE_YEARS", "EMPLOYMENT_YEARS", "AMT_INCOME_TOTAL", "AMT_CREDIT",
        "AMT_ANNUITY", "CREDIT_INCOME_RATIO", "ANNUITY_INCOME_RATIO",
        "CREDIT_ANNUITY_RATIO", "EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3",
        "EXT_SOURCE_MEAN", "EXT_SOURCE_MIN", "EXT_SOURCE_MAX",
    ] if c in numeric]
    preprocessor = ColumnTransformer([
        ("numeric", Pipeline([
            ("imputer", SimpleImputer(strategy="median", add_indicator=True)),
            ("scaler", StandardScaler()),
        ]), numeric),
        ("spline", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("spline", SplineTransformer(n_knots=5, degree=2, include_bias=False)),
            ("scaler", StandardScaler()),
        ]), spline_cols),
        ("categorical", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", min_frequency=10)),
        ]), categorical),
    ], remainder="drop")
    return Pipeline([
        ("preprocess", preprocessor),
        ("model", LogisticRegression(class_weight="balanced", solver="lbfgs", C=0.01, max_iter=300)),
    ])


def main() -> None:
    data = pd.read_csv(ROOT / "data.csv")
    target = pd.to_numeric(data["TARGET"], errors="coerce")
    labeled = data.loc[target.notna()].copy()
    y = target.loc[target.notna()].astype("int8")
    x = engineer(labeled.drop(columns=["TARGET", "SK_ID_CURR", "pd_old_model", "APPLICATION_DECISION", "TIME"], errors="ignore"))
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    start = time.perf_counter()
    result = cross_validate(
        make_pipeline(x), x, y, cv=cv, scoring="roc_auc",
        return_train_score=False, n_jobs=1,
    )
    elapsed = time.perf_counter() - start
    scores = result["test_score"]
    report = {
        "experiment": "baseline_current_enhanced_logistic",
        "protocol": "StratifiedKFold(n_splits=5, shuffle=True, random_state=42)",
        "preprocessing_inside_each_fold": True,
        "n_labeled": int(len(y)),
        "n_features_before_encoding": int(x.shape[1]),
        "fold_auc": [float(s) for s in scores],
        "mean_auc": float(scores.mean()),
        "std_auc": float(scores.std(ddof=1)),
        "best_fold_auc": float(scores.max()),
        "worst_fold_auc": float(scores.min()),
        "training_seconds": float(elapsed),
    }
    ARTIFACTS.mkdir(exist_ok=True)
    (ARTIFACTS / "baseline_5fold_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
