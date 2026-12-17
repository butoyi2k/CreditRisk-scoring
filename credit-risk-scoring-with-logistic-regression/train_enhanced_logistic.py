"""Evaluate an engineered, nonlinear-feature logistic regression baseline."""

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
from sklearn.preprocessing import OneHotEncoder, SplineTransformer, StandardScaler

ROOT = Path(__file__).resolve().parent
ARTIFACT_DIR = ROOT / "artifacts"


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


def make_preprocessor(x: pd.DataFrame) -> ColumnTransformer:
    numeric = x.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical = [c for c in x.columns if c not in numeric]
    spline_cols = [c for c in [
        "AGE_YEARS", "EMPLOYMENT_YEARS", "AMT_INCOME_TOTAL", "AMT_CREDIT",
        "AMT_ANNUITY", "CREDIT_INCOME_RATIO", "ANNUITY_INCOME_RATIO",
        "CREDIT_ANNUITY_RATIO", "EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3",
        "EXT_SOURCE_MEAN", "EXT_SOURCE_MIN", "EXT_SOURCE_MAX",
    ] if c in numeric]
    return ColumnTransformer([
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


def main() -> None:
    data = pd.read_csv(ROOT / "data.csv")
    target = pd.to_numeric(data.TARGET, errors="coerce")
    data = data.loc[target.notna()].copy()
    y = target.loc[target.notna()].astype("int8")
    drop = ["TARGET", "SK_ID_CURR", "pd_old_model", "APPLICATION_DECISION", "TIME"]
    x = engineer(data.drop(columns=drop, errors="ignore"))
    x_train, x_valid, y_train, y_valid = train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)
    pre = make_preprocessor(x_train)
    xt = pre.fit_transform(x_train)
    xv = pre.transform(x_valid)
    results = []
    for c_value in (0.01, 0.03, 0.1):
        model = LogisticRegression(class_weight="balanced", solver="lbfgs", max_iter=150, C=c_value)
        model.fit(xt, y_train)
        score = model.predict_proba(xv)[:, 1]
        results.append({"C": c_value, "roc_auc": float(roc_auc_score(y_valid, score)), "average_precision": float(average_precision_score(y_valid, score))})
    best = max(results, key=lambda row: row["roc_auc"])
    print(pd.DataFrame(results).to_string(index=False))
    print("Best:", best)
    ARTIFACT_DIR.mkdir(exist_ok=True)
    (ARTIFACT_DIR / "enhanced_logistic_report.json").write_text(json.dumps({"results": results, "best": best}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
