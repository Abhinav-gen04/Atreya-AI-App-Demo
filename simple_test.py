#!/usr/bin/env python3
"""
Simple test for the new diabetes triaging system.
"""

from src.diab_triage.triage import triage_questionnaire
from src.diab_triage.recommend import recommend

def test_type1_scenario():
    """Test Type-1 diabetes scenario."""
    print("=== Type-1 Diabetes Scenario ===")
    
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
    test_type1_scenario() 