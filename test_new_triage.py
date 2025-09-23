#!/usr/bin/env python3
"""
Test script for the new diabetes triaging system.
This demonstrates the four-category triaging with dosha scoring.
"""

import json
from src.diab_triage.triage import triage_questionnaire
from src.diab_triage.recommend import recommend
from src.diab_triage.schema import TriageCategory, DoshaScores


def test_minimal_risk():
    """Test minimal risk scenario."""
    print("=== Testing Minimal Risk Scenario ===")
    
    answers = {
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
        "emotions": [],
        "stress_relief": "regular",
        "family_history": "none",
        "ayur_temp": "kapha_balanced",
        "routine": "very_consistent"
    }
    
    triage_result = triage_questionnaire(answers)
    print(f"Category: {triage_result.category}")
    print(f"Confidence: {triage_result.confidence:.2f}")
    print(f"Severity Score: {triage_result.severity_score:.2f}")
    print(f"Dosha Scores: {triage_result.dosha_scores}")
    print(f"Red Flags: {triage_result.red_flags}")
    print(f"Escalation Flags: {triage_result.escalation_flags}")
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    print(f"\nPriorities: {plan['priorities']}")
    print(f"Retake Window: {plan['retake_window_days']} days")
    print(f"Rationale: {plan['rationale']}")
    print()


def test_pre_diabetic():
    """Test pre-diabetic scenario."""
    print("=== Testing Pre-Diabetic Scenario ===")
    
    answers = {
        "thirst_freq": "occasional",
        "urination_freq": "inc",
        "urine_quality": "clear",
        "appetite": "inc_no_sweets",
        "weight_trend": "stable_gain",
        "skin_infections": "occasional",
        "neuropathy": "none",
        "vision": "clear",
        "energy": "post_meal_fatigue",
        "pulse_temp": "balanced",
        "exercise": "2_3_week",
        "sleep_hours": "7_9",
        "insomnia": "occasionally",
        "diet_type": "carb_processed",
        "sweets_freq": "occasional",
        "post_meal_feel": "sluggish",
        "reflux": "occasionally",
        "late_night_meals": "occasionally",
        "stress": "moderate",
        "emotions": ["mood_swings"],
        "stress_relief": "occasional",
        "family_history": "extended",
        "ayur_temp": "kapha_balanced",
        "routine": "somewhat"
    }
    
    triage_result = triage_questionnaire(answers)
    print(f"Category: {triage_result.category}")
    print(f"Confidence: {triage_result.confidence:.2f}")
    print(f"Severity Score: {triage_result.severity_score:.2f}")
    print(f"Dosha Scores: {triage_result.dosha_scores}")
    print(f"Red Flags: {triage_result.red_flags}")
    print(f"Escalation Flags: {triage_result.escalation_flags}")
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    print(f"\nPriorities: {plan['priorities']}")
    print(f"Retake Window: {plan['retake_window_days']} days")
    print(f"Rationale: {plan['rationale']}")
    print()


def test_type2_diabetes():
    """Test Type-2 diabetes scenario."""
    print("=== Testing Type-2 Diabetes Scenario ===")
    
    answers = {
        "thirst_freq": "constant",
        "urination_freq": "frequent",
        "urine_quality": "cloudy",
        "appetite": "inc_sweets",
        "weight_trend": "stable_gain",
        "skin_infections": "frequent",
        "neuropathy": "occasional",
        "vision": "occasional_blur",
        "energy": "constant_fatigue",
        "pulse_temp": "warm",
        "exercise": "rare_never",
        "sleep_hours": "7_9",
        "insomnia": "frequently",
        "diet_type": "carb_processed",
        "sweets_freq": "frequent",
        "post_meal_feel": "heavy",
        "reflux": "frequently",
        "late_night_meals": "frequently",
        "stress": "high",
        "emotions": ["irritability", "depression"],
        "stress_relief": "never",
        "family_history": "immediate",
        "ayur_temp": "pitta_warm",
        "routine": "irregular"
    }
    
    triage_result = triage_questionnaire(answers)
    print(f"Category: {triage_result.category}")
    print(f"Confidence: {triage_result.confidence:.2f}")
    print(f"Severity Score: {triage_result.severity_score:.2f}")
    print(f"Dosha Scores: {triage_result.dosha_scores}")
    print(f"Red Flags: {triage_result.red_flags}")
    print(f"Escalation Flags: {triage_result.escalation_flags}")
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    print(f"\nPriorities: {plan['priorities']}")
    print(f"Retake Window: {plan['retake_window_days']} days")
    print(f"Rationale: {plan['rationale']}")
    print()


def test_type1_diabetes():
    """Test Type-1 diabetes scenario."""
    print("=== Testing Type-1 Diabetes Scenario ===")
    
    answers = {
        "thirst_freq": "constant",
        "urination_freq": "frequent",
        "urine_quality": "sticky",
        "appetite": "inc_sweets",
        "weight_trend": "rapid_loss",
        "skin_infections": "frequent",
        "neuropathy": "frequent",
        "vision": "frequent_blur",
        "energy": "constant_fatigue",
        "pulse_temp": "cool_irregular",
        "exercise": "rare_never",
        "sleep_hours": "lt5",
        "insomnia": "frequently",
        "diet_type": "protein_heavy",
        "sweets_freq": "frequent",
        "post_meal_feel": "sluggish",
        "reflux": "frequently",
        "late_night_meals": "frequently",
        "stress": "high",
        "emotions": ["anxiety", "depression"],
        "stress_relief": "never",
        "family_history": "immediate",
        "ayur_temp": "vata_cold",
        "routine": "irregular"
    }
    
    triage_result = triage_questionnaire(answers)
    print(f"Category: {triage_result.category}")
    print(f"Confidence: {triage_result.confidence:.2f}")
    print(f"Severity Score: {triage_result.severity_score:.2f}")
    print(f"Dosha Scores: {triage_result.dosha_scores}")
    print(f"Red Flags: {triage_result.red_flags}")
    print(f"Escalation Flags: {triage_result.escalation_flags}")
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    print(f"\nPriorities: {plan['priorities']}")
    print(f"Retake Window: {plan['retake_window_days']} days")
    print(f"Rationale: {plan['rationale']}")
    print()


if __name__ == "__main__":
    test_minimal_risk()
    test_pre_diabetic()
    test_type2_diabetes()
    test_type1_diabetes() 