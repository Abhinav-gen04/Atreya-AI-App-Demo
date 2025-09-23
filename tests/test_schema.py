from __future__ import annotations

from src.diab_triage.schema import QuestionnaireBase, QuestionnaireTrain


def test_questionnaire_base_validation():
    obj = {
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
        "urination_symptom": "none",
    }
    q = QuestionnaireBase(**obj)
    assert q.thirst_freq == "normal"


def test_questionnaire_train_requires_label():
    obj = {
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
        "urination_symptom": "none",
        "label": 1,
    }
    qt = QuestionnaireTrain(**obj)
    assert qt.label in (0, 1) 