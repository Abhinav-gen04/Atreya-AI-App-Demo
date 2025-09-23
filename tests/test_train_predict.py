from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from src.diab_triage.predict import Predictor
from src.diab_triage.utils import load_config, Paths


def run(cmd: list[str]) -> None:
    subprocess.check_call(cmd)


@pytest.mark.order(1)
def test_train_and_predict(tmp_path: Path):
    # Use real config and data generation
    run(["python", "scripts/simulate_data.py", "--n", "400"])  # smaller for test speed
    run(["python", "-m", "src.diab_triage.train", "--config", "config/config.yaml"])

    config = load_config("config/config.yaml")
    predictor = Predictor(paths=Paths.from_config(config), thresholds=config.get("thresholds", {}))

    sample = {
        "thirst_freq": "constant",
        "urination_freq": "frequent",
        "urine_quality": "sticky",
        "appetite": "inc_sweets",
        "weight_trend": "rapid_loss",
        "skin_infections": "frequent",
        "neuropathy": "frequent",
        "vision": "frequent_blur",
        "energy": "constant_fatigue",
        "pulse_temp": "warm",
        "exercise": "rare_never",
        "sleep_hours": "lt5",
        "insomnia": "frequently",
        "diet_type": "carb_processed",
        "sweets_freq": "frequent",
        "post_meal_feel": "heavy",
        "reflux": "frequently",
        "late_night_meals": "frequently",
        "stress": "high",
        "emotions": ["depression"],
        "stress_relief": "never",
        "family_history": "immediate",
        "ayur_temp": "pitta_warm",
        "routine": "irregular",
    }

    p, band, drivers = predictor.predict_one(sample)
    assert 0.0 <= p <= 1.0
    assert band in {"low", "moderate", "high"} 