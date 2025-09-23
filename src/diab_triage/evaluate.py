from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Dict

import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.calibration import calibration_curve
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    roc_curve,
    precision_recall_curve,
    confusion_matrix,
    brier_score_loss,
)

from .preprocessing import CATEGORICAL_FIELDS, dataframe_from_records
from .utils import Paths, ensure_dir, get_risk_band, load_config, logger, read_jsonl, write_json, load_joblib


def _get_base_estimator(calibrator):
    """Extract the underlying estimator from CalibratedClassifierCV if present."""
    try:
        # scikit-learn stores list of calibrated classifiers
        return calibrator.calibrated_classifiers_[0].estimator
    except Exception:
        return None


def evaluate(config: Dict[str, Any]) -> Dict[str, Any]:
    paths = Paths.from_config(config)
    ensure_dir(paths.reports_dir)
    ensure_dir(paths.reports_dir / "plots")

    records = read_jsonl(paths.data)
    df, y = dataframe_from_records(records)
    if y is None:
        raise ValueError("Evaluation requires labels")

    emotion_cols = [c for c in df.columns if c.startswith("emotion__") or c == "emotions_count"]
    feature_cols = CATEGORICAL_FIELDS + emotion_cols
    X = df[feature_cols].copy()

    preproc = load_joblib(paths.artifacts_dir / "triage_preproc.pkl")
    model = load_joblib(paths.artifacts_dir / "triage_model.pkl")
    try:
        calibrator = load_joblib(paths.artifacts_dir / "calibration.pkl")
        use_cal = True
    except Exception:
        calibrator = None
        use_cal = False

    X_enc = preproc.transform(X)
    proba = model.predict_proba(X_enc)[:, 1]
    if use_cal and calibrator is not None:
        proba = calibrator.predict_proba(X_enc)[:, 1]

    thresholds = config.get("thresholds", {"high": 0.6, "moderate": 0.3})
    bands = [get_risk_band(p, thresholds) for p in proba]

    auroc = float(roc_auc_score(y, proba))
    auprc = float(average_precision_score(y, proba))
    brier = float(brier_score_loss(y, proba))

    # Choose high threshold for confusion
    high_thr = float(thresholds.get("high", 0.6))
    preds = (proba >= high_thr).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, preds).ravel()
    sensitivity = float(tp / (tp + fn + 1e-12))
    specificity = float(tn / (tn + fp + 1e-12))

    # Plots
    fpr, tpr, _ = roc_curve(y, proba)
    prec, rec, _ = precision_recall_curve(y, proba)
    frac_pos, mean_pred = calibration_curve(y, proba, n_bins=10, strategy="uniform")

    plt.figure(figsize=(5, 4))
    plt.plot(fpr, tpr, label=f"AUROC={auroc:.3f}")
    plt.plot([0, 1], [0, 1], "--", color="gray")
    plt.xlabel("FPR"); plt.ylabel("TPR"); plt.legend(); plt.tight_layout()
    plt.savefig(paths.reports_dir / "plots" / "roc.png", dpi=150)
    plt.close()

    plt.figure(figsize=(5, 4))
    plt.plot(rec, prec, label=f"AUPRC={auprc:.3f}")
    plt.xlabel("Recall"); plt.ylabel("Precision"); plt.legend(); plt.tight_layout()
    plt.savefig(paths.reports_dir / "plots" / "pr.png", dpi=150)
    plt.close()

    plt.figure(figsize=(5, 4))
    plt.plot(mean_pred, frac_pos, marker="o")
    plt.plot([0, 1], [0, 1], "--", color="gray")
    plt.xlabel("Mean predicted value"); plt.ylabel("Fraction of positives"); plt.tight_layout()
    plt.savefig(paths.reports_dir / "plots" / "calibration.png", dpi=150)
    plt.close()

    # SHAP explainability on few samples
    try:
        import shap  # type: ignore

        base_est = model
        if use_cal and calibrator is not None:
            est = _get_base_estimator(calibrator)
            if est is not None:
                base_est = est
        explainer = shap.LinearExplainer(base_est, X_enc)  # type: ignore[arg-type]
        shap_values = explainer(X_enc)
        shap.plots.bar(shap_values, show=False)
        plt.tight_layout()
        plt.savefig(paths.reports_dir / "plots" / "shap_summary.png", dpi=150)
        plt.close()

        # Force plot for one sample
        shap.plots.force(shap_values[0], matplotlib=True, show=False)
        plt.tight_layout()
        plt.savefig(paths.reports_dir / "plots" / "shap_force.png", dpi=150)
        plt.close()
    except Exception as e:  # pragma: no cover - optional
        logger.info("SHAP plotting skipped: %s", e)

    metrics = {
        "AUROC": auroc,
        "AUPRC": auprc,
        "Brier": brier,
        "Sensitivity_at_high": sensitivity,
        "Specificity_at_high": specificity,
        "use_calibration": use_cal,
    }
    write_json(paths.reports_dir / "metrics.json", metrics)
    logger.info("Saved metrics to %s", paths.reports_dir / "metrics.json")
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, default="config/config.yaml")
    args = parser.parse_args()
    config = load_config(args.config)
    evaluate(config)


if __name__ == "__main__":
    main() 