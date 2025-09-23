from __future__ import annotations

import subprocess

from fastapi.testclient import TestClient

from src.diab_triage.service import build_app


def run(cmd: list[str]) -> None:
    subprocess.check_call(cmd)


def test_service_endpoints():
    # Ensure artifacts exist
    run(["python", "scripts/simulate_data.py", "--n", "300"])
    run(["python", "-m", "src.diab_triage.train", "--config", "config/config.yaml"])

    app = build_app("config/config.yaml")
    client = TestClient(app)

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    version = client.get("/version")
    assert version.status_code == 200

    payload = {
        "thirst_freq": "normal",
        "urination_freq": "normal",
        "urine_quality": "clear",
        "appetite": "normal",
        "weight_trend": "stable_gain",
        "skin_infections": "none",
        "neuropathy": "none",
        "vision": "clear",
        "energy": "steady",
        "pulse_temp": "balanced",
        "exercise": "daily",
        "sleep_hours": "7_9",
        "insomnia": "never",
        "diet_type": "balanced",
        "sweets_freq": "rare",
        "post_meal_feel": "energized",
        "reflux": "never",
        "late_night_meals": "never",
        "stress": "low",
        "emotions": ["anxiety"],
        "stress_relief": "regular",
        "family_history": "none",
        "ayur_temp": "kapha_balanced",
        "routine": "very_consistent",
        "tired_frequently": "no",
        "nervous_anxious": "no",
        "leg_foot_pain": "no",
        "burning_feet": "no",
        "preference_sweets": "no",
        "restlessness": "no",
        "easy_exhaustion": "no",
        "slow_healing_wounds": "no",
        "urination_symptom": "none"
    }

    score = client.post("/score", json=payload)
    assert score.status_code == 200
    body = score.json()
    assert 0.0 <= body["probability"] <= 1.0
    assert body["risk_band"] in {"low", "moderate", "high"}

    rec_req = {
        "triage_category": "pre_diabetic",
        "dosha_scores": {
            "kapha_score": "moderate",
            "pitta_score": "low", 
            "vata_score": "low",
            "dominant_dosha": "kapha"
        },
        "key_answers": {"stress": "high"},
        "red_flags": []
    }
    rec = client.post("/recommend", json=rec_req)
    assert rec.status_code == 200
    j = rec.json()
    assert isinstance(j["actions"], dict) 