"""Leakage-safe WoE/IV experiment with 5-fold logistic-regression evaluation."""

from pathlib import Path
import json
import time

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"
EPSILON = 0.5
N_BINS = 10


def engineer(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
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


class WoeIvEncoder:
    """Fit binning, WoE mappings and IV values on one training fold only."""

    def __init__(self, n_bins: int = N_BINS, smoothing: float = EPSILON):
        self.n_bins = n_bins
        self.smoothing = smoothing
        self.numeric_edges = {}
        self.mappings = {}
        self.iv = {}
        self.columns = []

    @staticmethod
    def _is_numeric(series: pd.Series) -> bool:
        return pd.api.types.is_numeric_dtype(series)

    def _make_bins(self, series: pd.Series, column: str) -> pd.Series:
        numeric = pd.to_numeric(series, errors="coerce")
        non_missing = numeric.dropna()
        if non_missing.empty:
            self.numeric_edges[column] = None
            return pd.Series("__MISSING__", index=series.index, dtype="string")
        quantiles = np.linspace(0, 1, self.n_bins + 1)
        edges = np.unique(non_missing.quantile(quantiles).to_numpy(dtype=float))
        self.numeric_edges[column] = edges
        result = pd.Series("__MISSING__", index=series.index, dtype="string")
        if len(edges) > 1:
            values = pd.cut(numeric, bins=edges, labels=False, include_lowest=True)
            result.loc[numeric.notna()] = values.loc[numeric.notna()].astype("Int64").astype("string")
        return result

    def _categories(self, frame: pd.DataFrame, column: str, fitting: bool) -> pd.Series:
        series = frame[column]
        if self._is_numeric(series):
            if fitting:
                return self._make_bins(series, column)
            edges = self.numeric_edges[column]
            numeric = pd.to_numeric(series, errors="coerce")
            result = pd.Series("__MISSING__", index=series.index, dtype="string")
            if edges is not None and len(edges) > 1:
                values = pd.cut(numeric, bins=edges, labels=False, include_lowest=True)
                valid = numeric.notna() & values.notna()
                result.loc[valid] = values.loc[valid].astype("Int64").astype("string")
            return result
        return series.astype("string").fillna("__MISSING__")

    def fit(self, frame: pd.DataFrame, target: pd.Series) -> "WoeIvEncoder":
        self.columns = list(frame.columns)
        good_total = float((target == 0).sum())
        bad_total = float((target == 1).sum())
        for column in self.columns:
            categories = self._categories(frame, column, fitting=True)
            table = pd.DataFrame({"category": categories, "target": target.to_numpy()}).groupby(
                "category", dropna=False
            )["target"].agg(["count", "sum"])
            bad = table["sum"].to_numpy(dtype=float)
            good = table["count"].to_numpy(dtype=float) - bad
            bad_dist = (bad + self.smoothing) / (bad_total + self.smoothing * len(table))
            good_dist = (good + self.smoothing) / (good_total + self.smoothing * len(table))
            woe = np.log(good_dist / bad_dist)
            iv = float(np.sum((good_dist - bad_dist) * woe))
            self.mappings[column] = dict(zip(table.index.astype(str), woe))
            self.iv[column] = iv
        return self

    def transform(self, frame: pd.DataFrame, selected: list[str] | None = None) -> pd.DataFrame:
        selected = self.columns if selected is None else selected
        result = {}
        for column in selected:
            categories = self._categories(frame, column, fitting=False).astype(str)
            result[column] = categories.map(self.mappings[column]).fillna(0.0).to_numpy()
        return pd.DataFrame(result, index=frame.index)


def run() -> None:
    data = pd.read_csv(ROOT / "data.csv")
    target = pd.to_numeric(data["TARGET"], errors="coerce")
    labeled = data.loc[target.notna()].copy()
    y = target.loc[target.notna()].astype("int8").reset_index(drop=True)
    drop = ["TARGET", "SK_ID_CURR", "pd_old_model", "APPLICATION_DECISION", "TIME"]
    x = engineer(labeled.drop(columns=drop, errors="ignore")).reset_index(drop=True)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    configs = [(selection, penalty, c) for selection in ("all", "iv>=0.02") for penalty in ("l1", "l2") for c in (0.001, 0.01, 0.1, 1.0, 10.0)]
    fold_scores = {f"{selection}|{penalty}|C={c}": [] for selection, penalty, c in configs}
    fold_feature_counts = []
    started = time.perf_counter()
    for fold, (train_idx, valid_idx) in enumerate(cv.split(x, y), start=1):
        x_train, x_valid = x.iloc[train_idx], x.iloc[valid_idx]
        y_train, y_valid = y.iloc[train_idx], y.iloc[valid_idx]
        encoder = WoeIvEncoder().fit(x_train, y_train)
        selected = [c for c, value in encoder.iv.items() if value >= 0.02]
        fold_feature_counts.append({"fold": fold, "all": len(encoder.columns), "iv>=0.02": len(selected)})
        transformed = {
            "all": encoder.transform(x_train),
            "iv>=0.02": encoder.transform(x_train, selected),
        }
        valid_transformed = {
            "all": encoder.transform(x_valid),
            "iv>=0.02": encoder.transform(x_valid, selected),
        }
        for selection, penalty, c_value in configs:
            scaler = StandardScaler()
            train_matrix = scaler.fit_transform(transformed[selection])
            valid_matrix = scaler.transform(valid_transformed[selection])
            model = LogisticRegression(C=c_value, penalty=penalty, solver="liblinear", class_weight="balanced", max_iter=300)
            model.fit(train_matrix, y_train)
            score = model.predict_proba(valid_matrix)[:, 1]
            fold_scores[f"{selection}|{penalty}|C={c_value}"].append(float(roc_auc_score(y_valid, score)))
    summary = []
    for configuration, scores in fold_scores.items():
        values = np.asarray(scores)
        summary.append({
            "configuration": configuration,
            "fold_auc": scores,
            "mean_auc": float(values.mean()),
            "std_auc": float(values.std(ddof=1)),
            "best_fold_auc": float(values.max()),
            "worst_fold_auc": float(values.min()),
        })
    summary.sort(key=lambda row: row["mean_auc"], reverse=True)
    report = {
        "experiment": "woe_iv_logistic",
        "protocol": "StratifiedKFold(n_splits=5, shuffle=True, random_state=42)",
        "preprocessing_inside_each_fold": True,
        "woe_fit_on_training_fold_only": True,
        "iv_fit_on_training_fold_only": True,
        "fold_feature_counts": fold_feature_counts,
        "results": summary,
        "training_seconds": time.perf_counter() - started,
    }
    ARTIFACTS.mkdir(exist_ok=True)
    (ARTIFACTS / "woe_iv_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"best": summary[0], "fold_feature_counts": fold_feature_counts, "training_seconds": report["training_seconds"]}, indent=2))


if __name__ == "__main__":
    run()
