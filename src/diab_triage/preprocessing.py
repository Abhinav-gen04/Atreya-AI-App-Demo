from __future__ import annotations

from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

EMOTION_OPTIONS: List[str] = ["anxiety", "depression", "irritability", "mood_swings"]

# All fields except label
CATEGORICAL_FIELDS: List[str] = [
    "thirst_freq",
    "urination_freq",
    "urine_quality",
    "appetite",
    "weight_trend",
    "skin_infections",
    "neuropathy",
    "vision",
    "energy",
    "pulse_temp",
    "exercise",
    "sleep_hours",
    "insomnia",
    "diet_type",
    "sweets_freq",
    "post_meal_feel",
    "reflux",
    "late_night_meals",
    "stress",
    # emotions handled separately
    "stress_relief",
    "family_history",
    "ayur_temp",
    "routine",
]


def expand_emotions(records: List[Dict[str, Any]]) -> pd.DataFrame:
    df = pd.DataFrame(records)
    # Ensure emotions column exists
    if "emotions" not in df.columns:
        df["emotions"] = [[] for _ in range(len(df))]
    # Create boolean columns for each emotion and a count
    for emo in EMOTION_OPTIONS:
        df[f"emotion__{emo}"] = df["emotions"].apply(lambda xs: int(emo in (xs or [])))
    df["emotions_count"] = df["emotions"].apply(lambda xs: int(len(xs or [])))
    df = df.drop(columns=["emotions"], errors="ignore")
    return df


def build_preprocessor(cat_features: List[str]) -> ColumnTransformer:
    # OneHotEncoder for all categoricals. Use explicit category for missing by treating None as unknown
    ohe = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    transformer = ColumnTransformer(
        transformers=[("categorical", ohe, cat_features)],
        remainder="drop",
        verbose_feature_names_out=False,
    )
    return transformer


def build_pipeline(cat_features: List[str]) -> Pipeline:
    preproc = build_preprocessor(cat_features)
    pipe = Pipeline(steps=[("preprocessor", preproc)])
    return pipe


def dataframe_from_records(records: List[Dict[str, Any]]) -> Tuple[pd.DataFrame, np.ndarray | None]:
    df = expand_emotions(records)
    labels: np.ndarray | None = None
    if "label" in df.columns:
        labels = df["label"].astype(int).to_numpy()
        df = df.drop(columns=["label"])
    # Fill missing with explicit string "unknown"
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].fillna("unknown")
    return df, labels


def get_feature_names(fitted_preproc: ColumnTransformer, input_df: pd.DataFrame) -> List[str]:
    pre = fitted_preproc
    ohe: OneHotEncoder = pre.named_transformers_["categorical"]  # type: ignore[index]
    base_cols = pre.transformers_[0][2]  # categorical columns list
    categories = ohe.categories_
    feature_names: List[str] = []
    for col, cats in zip(base_cols, categories, strict=True):
        for cat in cats:
            feature_names.append(f"{col}={cat}")
    return feature_names 