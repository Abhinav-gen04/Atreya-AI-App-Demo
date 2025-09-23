#!/usr/bin/env python3
"""
Comprehensive showcase for the Ayurveda-informed Diabetes Triage AI Model.
This script demonstrates all the model's capabilities and features.
"""

import json
import requests
import time
from typing import Dict, Any
from src.diab_triage.triage import triage_questionnaire
from src.diab_triage.recommend import recommend

def print_header(title: str):
    """Print a formatted header."""
    print("\n" + "="*60)
    print(f"🎯 {title}")
    print("="*60)

def print_subheader(title: str):
    """Print a formatted subheader."""
    print(f"\n📋 {title}")
    print("-" * 40)

def showcase_model_overview():
    """Showcase the model overview and capabilities."""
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

def showcase_type1_scenario():
    """Showcase Type-1 diabetes scenario."""
    print_subheader("TYPE-1 DIABETES SCENARIO")
    
    # Type-1 diabetes symptoms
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
    
    print("📊 **Patient Symptoms:**")
    for key, value in answers.items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    
    # Run triage
    triage_result = triage_questionnaire(answers)
    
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
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    
    print(f"\n💡 **Personalized Recommendations:**")
    print(f"   • Priorities: {', '.join(plan['priorities'])}")
    print(f"   • Diet Focus: {', '.join(plan['diet']['focus'])}")
    print(f"   • Diet Limit: {', '.join(plan['diet']['limit'])}")
    print(f"   • Movement: {plan['movement']}")
    print(f"   • Stress/Sleep: {plan['stress_sleep']}")
    print(f"   • Medical Next Step: {plan['medical_next_step']}")
    print(f"   • Retake Window: {plan['retake_window_days']} days")
    print(f"   • Rationale: {plan['rationale']}")

def showcase_type2_scenario():
    """Showcase Type-2 diabetes scenario."""
    print_subheader("TYPE-2 DIABETES SCENARIO")
    
    # Type-2 diabetes symptoms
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
    
    print("📊 **Patient Symptoms:**")
    for key, value in answers.items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    
    # Run triage
    triage_result = triage_questionnaire(answers)
    
    print(f"\n🔍 **Triage Results:**")
    print(f"   • Category: {triage_result.category}")
    print(f"   • Confidence: {triage_result.confidence:.2f}")
    print(f"   • Severity Score: {triage_result.severity_score:.2f}")
    print(f"   • Dominant Dosha: {triage_result.dosha_scores.dominant_dosha}")
    
    print(f"\n🚨 **Red Flags Detected:**")
    for flag in triage_result.red_flags:
        print(f"   • {flag.replace('_', ' ').title()}")
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    
    print(f"\n💡 **Personalized Recommendations:**")
    print(f"   • Priorities: {', '.join(plan['priorities'])}")
    print(f"   • Diet Focus: {', '.join(plan['diet']['focus'])}")
    print(f"   • Diet Limit: {', '.join(plan['diet']['limit'])}")
    print(f"   • Movement: {plan['movement']}")
    print(f"   • Stress/Sleep: {plan['stress_sleep']}")
    print(f"   • Medical Next Step: {plan['medical_next_step']}")
    print(f"   • Retake Window: {plan['retake_window_days']} days")

def showcase_minimal_risk_scenario():
    """Showcase minimal risk scenario."""
    print_subheader("MINIMAL RISK SCENARIO")
    
    # Minimal risk symptoms
    answers = {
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
    for key, value in answers.items():
        print(f"   • {key.replace('_', ' ').title()}: {value}")
    
    # Run triage
    triage_result = triage_questionnaire(answers)
    
    print(f"\n🔍 **Triage Results:**")
    print(f"   • Category: {triage_result.category}")
    print(f"   • Confidence: {triage_result.confidence:.2f}")
    print(f"   • Severity Score: {triage_result.severity_score:.2f}")
    print(f"   • Dominant Dosha: {triage_result.dosha_scores.dominant_dosha}")
    
    # Get recommendations
    plan = recommend(triage_result.category, triage_result.dosha_scores, answers, triage_result.red_flags)
    
    print(f"\n💡 **Personalized Recommendations:**")
    print(f"   • Priorities: {', '.join(plan['priorities'])}")
    print(f"   • Diet Focus: {', '.join(plan['diet']['focus'])}")
    print(f"   • Movement: {plan['movement']}")
    print(f"   • Stress/Sleep: {plan['stress_sleep']}")
    print(f"   • Medical Next Step: {plan['medical_next_step']}")
    print(f"   • Retake Window: {plan['retake_window_days']} days")

def showcase_api_usage():
    """Showcase API usage."""
    print_subheader("API USAGE DEMONSTRATION")
    
    base_url = "http://localhost:8000"
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ API is running and healthy")
        else:
            print("❌ API health check failed")
            return
    except requests.exceptions.ConnectionError:
        print("❌ API is not running. Start it with: python -m src.diab_triage.service --config config/config.yaml")
        return
    
    # Test version endpoint
    try:
        response = requests.get(f"{base_url}/version")
        if response.status_code == 200:
            version_info = response.json()
            print(f"📋 **API Version Info:**")
            print(f"   • Model Version: {version_info.get('model_version', 'N/A')}")
            print(f"   • Policy Version: {version_info.get('policy_version', 'N/A')}")
    except Exception as e:
        print(f"❌ Version check failed: {e}")
    
    # Test scoring endpoint
    print(f"\n🔍 **Testing /score endpoint:**")
    
    sample_answers = {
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
    
    try:
        response = requests.post(f"{base_url}/score", json=sample_answers)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Score API Response:")
            print(f"   • Probability: {result.get('probability', 'N/A'):.3f}")
            print(f"   • Risk Band: {result.get('risk_band', 'N/A')}")
            print(f"   • Triage Category: {result.get('triage_result', {}).get('category', 'N/A')}")
            print(f"   • Severity Score: {result.get('triage_result', {}).get('severity_score', 'N/A')}")
            print(f"   • Model Version: {result.get('model_version', 'N/A')}")
        else:
            print(f"❌ Score API failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Score API error: {e}")

def showcase_ayurvedic_features():
    """Showcase Ayurvedic features."""
    print_subheader("AYURVEDIC INTEGRATION FEATURES")
    
    print("""
🌿 **Dosha Scoring System:**

1. **Kapha Dosha (Earth + Water)**
   • Indicators: Heaviness, stability, accumulation
   • Symptoms: Weight gain, sluggishness, sweet cravings
   • Recommendations: Light, warm, bitter foods; increased movement

2. **Pitta Dosha (Fire + Water)**
   • Indicators: Heat, intensity, transformation
   • Symptoms: Irritability, inflammation, excess thirst
   • Recommendations: Cooling foods and herbs; regular meal timing

3. **Vata Dosha (Air + Ether)**
   • Indicators: Movement, irregularity, dryness
   • Symptoms: Anxiety, irregular appetite, weight loss
   • Recommendations: Warm, nourishing foods; consistent routines

🔄 **Personalization Logic:**
• Each patient gets a dosha score based on symptoms
• Recommendations are tailored to balance dominant dosha
• Seasonal considerations are incorporated
• Lifestyle modifications address dosha imbalances
""")

def showcase_clinical_safety():
    """Showcase clinical safety features."""
    print_subheader("CLINICAL SAFETY FEATURES")
    
    print("""
🛡️ **Safety Mechanisms:**

1. **No Medical Diagnosis**
   • System provides educational screening only
   • Does not diagnose diabetes or any medical condition
   • Clear disclaimers throughout

2. **Red Flag Detection**
   • Sticky urine → Immediate clinical review
   • Rapid weight loss → Urgent medical attention
   • Frequent vision changes → Ophthalmology referral
   • Frequent neuropathy → Neurology evaluation
   • Excess thirst with frequent urination → Endocrine workup

3. **Escalation Protocols**
   • High severity scores (≥7.0) trigger escalation
   • Presence of red flags requires clinical review
   • Vata-dominant patterns with symptoms → urgent care
   • Type-1 diabetes indicators → immediate medical attention

4. **Monitoring Recommendations**
   • Appropriate retake windows (7-60 days)
   • Regular self-monitoring guidance
   • Clinical follow-up schedules
   • Emergency contact information
""")

def main():
    """Run the complete showcase."""
    print_header("AYURVEDA-INFORMED DIABETES TRIAGE AI MODEL - COMPLETE SHOWCASE")
    
    # Overview
    showcase_model_overview()
    
    # Ayurvedic features
    showcase_ayurvedic_features()
    
    # Clinical safety
    showcase_clinical_safety()
    
    # Scenarios
    showcase_type1_scenario()
    showcase_type2_scenario()
    showcase_minimal_risk_scenario()
    
    # API demonstration
    showcase_api_usage()
    
    print_header("SHOWCASE COMPLETE")
    print("""
🎉 **Key Takeaways:**

✅ **Innovative Approach**: Combines traditional ML with Ayurvedic wisdom
✅ **Clinical Safety**: Comprehensive guardrails and escalation protocols  
✅ **Personalization**: Dosha-based recommendations for individual needs
✅ **Four-Category System**: Precise triage from minimal risk to urgent care
✅ **Production Ready**: FastAPI service with comprehensive testing
✅ **Educational Focus**: Wellness support without medical diagnosis

🚀 **Next Steps:**
• Deploy to production environment
• Integrate with healthcare systems
• Conduct clinical validation studies
• Expand to other chronic conditions
""")

if __name__ == "__main__":
    main() 