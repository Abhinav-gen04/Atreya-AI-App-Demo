from __future__ import annotations

from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd

from .preprocessing import CATEGORICAL_FIELDS, dataframe_from_records
from .triage import triage_questionnaire
from .utils import Paths, get_risk_band, load_joblib


class Predictor:
    def __init__(self, paths: Paths, thresholds: Dict[str, float], shap_top_k: int = 3) -> None:
        self.paths = paths
        self.preproc = load_joblib(paths.artifacts_dir / "triage_preproc.pkl")
        self.model = load_joblib(paths.artifacts_dir / "triage_model.pkl")
        try:
            self.calibrator = load_joblib(paths.artifacts_dir / "calibration.pkl")
            self.use_calibration = True
        except Exception:
            self.calibrator = None
            self.use_calibration = False
        try:
            self.feature_names: List[str] = load_joblib(paths.artifacts_dir / "feature_names.pkl")
        except Exception:
            self.feature_names = []
        self.thresholds = thresholds
        self.shap_top_k = shap_top_k

    def _fallback_linear_contrib(self, x_row: np.ndarray) -> List[Dict[str, float]]:
        # Works for linear models with coef_
        try:
            coef = np.ravel(getattr(self.model, "coef_"))
            values = np.ravel(x_row)
            contrib = coef * values
            names = self.feature_names if self.feature_names else [f"f{i}" for i in range(len(contrib))]
            pairs = sorted(zip(names, contrib), key=lambda x: abs(float(x[1])), reverse=True)[: self.shap_top_k]
            return [{"feature": n, "contribution": float(v)} for n, v in pairs]
        except Exception:
            return []

    def predict_one(self, record: Dict[str, Any]) -> Tuple[float, str, List[Dict[str, float]]]:
        df, _ = dataframe_from_records([record])
        emotion_cols = [c for c in df.columns if c.startswith("emotion__") or c == "emotions_count"]
        feature_cols = CATEGORICAL_FIELDS + emotion_cols
        X = df[feature_cols]
        X_enc = self.preproc.transform(X)
        proba = self.model.predict_proba(X_enc)[:, 1]
        if self.use_calibration and self.calibrator is not None:
            proba = self.calibrator.predict_proba(X_enc)[:, 1]
        p = float(proba[0])
        band = get_risk_band(p, self.thresholds)
        # Top drivers via SHAP if available, else linear fallback
        top_drivers: List[Dict[str, float]] = []
        try:
            import shap  # type: ignore

            explainer = shap.Explainer(self.model, X_enc)
            sv = explainer(X_enc)
            vals = sv.values[0]
            names = self.feature_names if self.feature_names else [f"f{i}" for i in range(len(vals))]
            pairs = sorted(zip(names, vals), key=lambda x: abs(float(x[1])), reverse=True)[: self.shap_top_k]
            top_drivers = [{"feature": n, "contribution": float(v)} for n, v in pairs]
        except Exception:
            top_drivers = self._fallback_linear_contrib(X_enc[0])
        return p, band, top_drivers

    def triage_one(self, record: Dict[str, Any]) -> Tuple[float, str, List[Dict[str, float]], Any]:
        """
        Enhanced prediction that includes the new triaging system.
        Returns: (probability, risk_band, top_drivers, triage_result)
        """
        # Get traditional prediction
        p, band, drivers = self.predict_one(record)
        
        # Get new triaging result
        triage_result = triage_questionnaire(record)
        
        return p, band, drivers, triage_result 