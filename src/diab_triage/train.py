from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss

try:
    from lightgbm import LGBMClassifier  # type: ignore
except Exception:  # pragma: no cover - optional
    LGBMClassifier = None  # type: ignore

from .preprocessing import CATEGORICAL_FIELDS, dataframe_from_records, build_pipeline, get_feature_names
from .utils import Paths, ensure_dir, load_config, logger, read_jsonl, save_joblib


RANDOM_STATE = 42


def build_model(algorithm: str, config: Dict[str, Any]):
    if algorithm == "logreg":
        model = LogisticRegression(
            penalty="elasticnet",
            solver="saga",
            l1_ratio=float(config["model"].get("l1_ratio", 0.5)),
            C=float(config["model"].get("C", 1.0)),
            max_iter=int(config["model"].get("max_iter", 2000)),
            class_weight=config["model"].get("class_weight", "balanced"),
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )
        return model
    if algorithm == "lgbm":
        if LGBMClassifier is None:
            raise RuntimeError("LightGBM not installed. Install extras: pip install -e .[lgbm]")
        model = LGBMClassifier(
            n_estimators=400,
            max_depth=-1,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            reg_alpha=0.0,
            reg_lambda=0.0,
            random_state=RANDOM_STATE,
            class_weight=config["model"].get("class_weight", "balanced"),
            n_jobs=-1,
        )
        return model
    raise ValueError(f"Unknown algorithm: {algorithm}")


def train(config: Dict[str, Any]) -> Dict[str, Any]:
    paths = Paths.from_config(config)
    ensure_dir(paths.artifacts_dir)
    ensure_dir(paths.reports_dir)

    logger.info("Loading data from %s", paths.data)
    records = read_jsonl(paths.data)
    df, labels = dataframe_from_records(records)
    if labels is None:
        raise ValueError("Training data must include labels")

    # Keep data columns ordered: categorical fields + expanded emotion columns
    emotion_cols = [c for c in df.columns if c.startswith("emotion__") or c == "emotions_count"]
    feature_cols = CATEGORICAL_FIELDS + emotion_cols
    X = df[feature_cols].copy()

    pipe = build_pipeline(cat_features=feature_cols)
    logger.info("Fitting preprocessing pipeline")
    X_enc = pipe.fit_transform(X)

    # Cross-validated probabilities for evaluation
    skf = StratifiedKFold(n_splits=int(config.get("calibration", {}).get("cv", 5)), shuffle=True, random_state=RANDOM_STATE)

    algorithm = config.get("model", {}).get("algorithm", "logreg")
    base_model = build_model(algorithm, config)

    logger.info("Training base model with CV predictions")
    prob_cv = cross_val_predict(
        base_model,
        X_enc,
        labels,
        cv=skf,
        method="predict_proba",
        n_jobs=-1,
    )[:, 1]

    # Fit on full data
    base_model.fit(X_enc, labels)

    # Optional calibration
    calibrated = False
    calibrator = None
    if config.get("calibration", {}).get("enabled", True):
        method = "isotonic" if config.get("calibration", {}).get("method", "isotonic") == "isotonic" else "sigmoid"
        logger.info("Fitting probability calibrator: %s", method)
        calibrator = CalibratedClassifierCV(base_model, cv=skf, method=method)
        calibrator.fit(X_enc, labels)
        calibrated = True

    # Save artifacts
    preproc_path = paths.artifacts_dir / "triage_preproc.pkl"
    model_path = paths.artifacts_dir / "triage_model.pkl"
    calib_path = paths.artifacts_dir / "calibration.pkl"

    save_joblib(preproc_path, pipe)
    save_joblib(model_path, base_model)
    if calibrator is not None:
        save_joblib(calib_path, calibrator)

    # Save feature names for SHAP inspection
    feature_names = get_feature_names(pipe.named_steps["preprocessor"], X)
    save_joblib(paths.artifacts_dir / "feature_names.pkl", feature_names)

    # Compute quick metrics for training run
    auroc = float(roc_auc_score(labels, prob_cv))
    auprc = float(average_precision_score(labels, prob_cv))
    brier = float(brier_score_loss(labels, prob_cv))

    logger.info("Training complete. AUROC=%.3f AUPRC=%.3f Brier=%.3f", auroc, auprc, brier)

    return {
        "auroc": auroc,
        "auprc": auprc,
        "brier": brier,
        "calibrated": calibrated,
        "n_samples": int(len(labels)),
        "n_features": int(X_enc.shape[1]),
        "algorithm": algorithm,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, default="config/config.yaml")
    args = parser.parse_args()
    config = load_config(args.config)
    train(config)


if __name__ == "__main__":
    main() 