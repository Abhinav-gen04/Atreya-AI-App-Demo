from fastapi.testclient import TestClient
from src.diab_triage.service import app

client = TestClient(app)

def test_score_endpoint():
    payload = {
        "thirst_freq": "occasional",
        "urination_freq": "frequent",
        "urine_quality": "cloudy",
        "appetite": "inc_sweets",
        "weight_trend": "rapid_loss",
        "skin_infections": "occasional",
        "neuropathy": "frequent",
        "vision": "frequent_blur",
        "energy": "constant_fatigue",
        "pulse_temp": "warm",
        "exercise": "rare_never",
        "sleep_hours": "lt5",
        "insomnia": "frequently",
        "diet_type": "carb_processed",
        "sweets_freq": "frequent",
        "post_meal_feel": "sluggish",
        "reflux": "occasionally",
        "late_night_meals": "frequently",
        "stress": "high",
        "emotions": ["anxiety", "irritability"],
        "stress_relief": "never",
        "family_history": "immediate",
        "ayur_temp": "kapha_balanced",
        "routine": "irregular",
        "tired_frequently": "yes",
        "nervous_anxious": "no",
        "leg_foot_pain": "yes",
        "burning_feet": "no",
        "preference_sweets": "yes",
        "restlessness": "no",
        "easy_exhaustion": "yes",
        "slow_healing_wounds": "no",
        "urination_symptom": "burning_itching"
    }

    response = client.post("/score", json=payload)
    assert response.status_code == 200, response.json()
    print(response.json())
