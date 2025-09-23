#!/usr/bin/env python3
"""
Simple showcase for the Ayurveda-informed Diabetes Triage AI Model.
"""

from src.diab_triage.triage import triage_questionnaire
from src.diab_triage.recommend import recommend

def print_header(title):
    print("\n" + "="*60)
    print(f"🎯 {title}")
    print("="*60)

def print_subheader(title):
    print(f"\n📋 {title}")
    print("-" * 40)

def main():
    print_header("AYURVEDA-INFORMED DIABETES TRIAGE AI MODEL")
    
    print("""
🌟 **Model Capabilities:**

1. **Four-Category Triage System**
   • Minimal Risk (Non-Prameha)
   • Pre-diabetic (Pre-Prameha/Early Kapha) 
   • Type-2 Diabetes (Kapha→Pitta)
   • Type-1 Diabetes (Vata/Madhumeha)

2. **Ayurvedic Integration**
   • Dosha Scoring (Vata/Pitta/Kapha)
   • Personalized recommendations based on constitution
   • Seasonal and lifestyle considerations

3. **Clinical Safety Features**
   • Red flag detection
   • Escalation protocols
   • Clinical referral triggers
   • No medical diagnosis (educational tool only)

4. **Personalized Recommendations**
   • Diet and lifestyle modifications
   • Movement and exercise guidance
   • Stress management techniques
   • Monitoring schedules
""")

    # Test Type-1 Diabetes Scenario
    print_subheader("TYPE-1 DIABETES SCENARIO")
    
    type1_answers = {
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
    
    print("📊 **Patient Symptoms:**")
    for key, value in type1_answers.items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    
    triage_result = triage_questionnaire(type1_answers)
    
    print(f"\n🔍 **Triage Results:**")
    print(f"   • Category: {triage_result.category}")
    print(f"   • Confidence: {triage_result.confidence:.2f}")
    print(f"   • Severity Score: {triage_result.severity_score:.2f}")
    print(f"   • Dominant Dosha: {triage_result.dosha_scores.dominant_dosha}")
    
    print(f"\n🚨 **Red Flags Detected:**")
    for flag in triage_result.red_flags:
        print(f"   • {flag.replace('_', ' ').title()}")
    
    print(f"\n⚠️ **Escalation Flags:**")
    for flag in triage_result.escalation_flags:
        print(f"   • {flag.replace('_', ' ').title()}")
    
    plan = recommend(triage_result.category, triage_result.dosha_scores, type1_answers, triage_result.red_flags)
    
    print(f"\n💡 **Personalized Recommendations:**")
    print(f"   • Priorities: {', '.join(plan['priorities'])}")
    print(f"   • Actions: {', '.join(plan['actions'])}")
    print(f"   • Monitoring: {', '.join(plan['monitoring'])}")
    print(f"   • Escalation Flags: {', '.join(plan['escalation_flags'])}")
    print(f"   • Retake Window: {plan['retake_window_days']} days")
    print(f"   • Rationale: {plan['rationale']}")

    # Test Type-2 Diabetes Scenario
    print_subheader("TYPE-2 DIABETES SCENARIO")
    
    type2_answers = {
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
    
    print("📊 **Patient Symptoms:**")
    for key, value in type2_answers.items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    
    triage_result = triage_questionnaire(type2_answers)
    
    print(f"\n🔍 **Triage Results:**")
    print(f"   • Category: {triage_result.category}")
    print(f"   • Confidence: {triage_result.confidence:.2f}")
    print(f"   • Severity Score: {triage_result.severity_score:.2f}")
    print(f"   • Dominant Dosha: {triage_result.dosha_scores.dominant_dosha}")
    
    print(f"\n🚨 **Red Flags Detected:**")
    for flag in triage_result.red_flags:
        print(f"   • {flag.replace('_', ' ').title()}")
    
    plan = recommend(triage_result.category, triage_result.dosha_scores, type2_answers, triage_result.red_flags)
    
    print(f"\n💡 **Personalized Recommendations:**")
    print(f"   • Priorities: {', '.join(plan['priorities'])}")
    print(f"   • Actions: {', '.join(plan['actions'])}")
    print(f"   • Monitoring: {', '.join(plan['monitoring'])}")
    print(f"   • Retake Window: {plan['retake_window_days']} days")

    # Test Minimal Risk Scenario
    print_subheader("MINIMAL RISK SCENARIO")
    
    minimal_answers = {
        "thirst_freq": "normal",
        "urination_freq": "normal",
        "urine_quality": "clear",
        "appetite": "normal",
        "weight_trend": "stable",
        "skin_infections": "rare",
        "neuropathy": "never",
        "vision": "normal",
        "energy": "good",
        "pulse_temp": "normal",
        "exercise": "regular",
        "sleep_hours": "7_9",
        "insomnia": "rarely",
        "diet_type": "balanced",
        "sweets_freq": "occasional",
        "post_meal_feel": "satisfied",
        "reflux": "rarely",
        "late_night_meals": "rarely",
        "stress": "low",
        "emotions": ["content"],
        "stress_relief": "regular",
        "family_history": "none",
        "ayur_temp": "balanced",
        "routine": "regular"
    }
    
    print("📊 **Patient Symptoms:**")
    for key, value in minimal_answers.items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    
    triage_result = triage_questionnaire(minimal_answers)
    
    print(f"\n🔍 **Triage Results:**")
    print(f"   • Category: {triage_result.category}")
    print(f"   • Confidence: {triage_result.confidence:.2f}")
    print(f"   • Severity Score: {triage_result.severity_score:.2f}")
    print(f"   • Dominant Dosha: {triage_result.dosha_scores.dominant_dosha}")
    
    plan = recommend(triage_result.category, triage_result.dosha_scores, minimal_answers, triage_result.red_flags)
    
    print(f"\n💡 **Personalized Recommendations:**")
    print(f"   • Priorities: {', '.join(plan['priorities'])}")
    print(f"   • Actions: {', '.join(plan['actions'])}")
    print(f"   • Monitoring: {', '.join(plan['monitoring'])}")
    print(f"   • Retake Window: {plan['retake_window_days']} days")

    print_header("SHOWCASE COMPLETE")
    print("""
🎉 **Key Takeaways:**

✅ **Innovative Approach**: Combines traditional ML with Ayurvedic wisdom
✅ **Clinical Safety**: Comprehensive guardrails and escalation protocols  
✅ **Personalization**: Dosha-based recommendations for individual needs
✅ **Four-Category System**: Precise triage from minimal risk to urgent care
✅ **Production Ready**: Comprehensive testing and validation
✅ **Educational Focus**: Wellness support without medical diagnosis

🚀 **Next Steps:**
• Deploy to production environment
• Integrate with healthcare systems
• Conduct clinical validation studies
• Expand to other chronic conditions
""")

if __name__ == "__main__":
    main() 