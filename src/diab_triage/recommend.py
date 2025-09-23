from __future__ import annotations

from typing import Dict, List, Tuple

from .schema import TriageCategory, DoshaScores
from .utils import POLICY_VERSION


def _minimal_risk_plan(dosha_scores: DoshaScores, key_answers: Dict) -> Dict:
    """
    Minimal Risk — Non-Prameha base plan with dosha-specific modifications.
    """
    priorities = [
        "Maintain 7–9 hours of sleep",
        "Engage in daily movement (walking, yoga)",
        "Follow balanced plate: ½ vegetables, ¼ protein, ¼ whole carbs",
        "Perform quarterly self-checks for glycemic markers"
    ]
    
    actions = {
        "food": {
            "structure": "Three balanced meals daily",
            "plate_composition": "½ vegetables, ¼ protein, ¼ whole carbs",
            "timing": "Regular meal times, avoid late night eating",
            "dosha_modifications": {}
        },
        "movement": {
            "frequency": "Daily movement (30-45 minutes)",
            "types": ["Walking", "Yoga", "Light strength training"],
            "post_meal": "10-15 minute gentle walk after meals"
        },
        "lifestyle": {
            "sleep": "7-9 hours nightly",
            "stress_management": "Daily relaxation practice (5-10 minutes)",
            "routine": "Consistent daily schedule"
        }
    }
    
    # Dosha-specific modifications
    if dosha_scores.kapha_score in ["moderate", "high", "dominant"]:
        actions["food"]["dosha_modifications"]["kapha"] = {
            "emphasis": "Light, warm, bitter/astringent foods",
            "avoid": "Heavy, cold, sweet foods",
            "timing": "Lighter dinner, early dinner"
        }
    
    if dosha_scores.pitta_score in ["moderate", "high", "dominant"]:
        actions["food"]["dosha_modifications"]["pitta"] = {
            "emphasis": "Cooling foods and herbs",
            "avoid": "Very spicy, hot foods",
            "timing": "Regular meals, avoid skipping"
        }
    
    if dosha_scores.vata_score in ["moderate", "high", "dominant"]:
        actions["food"]["dosha_modifications"]["vata"] = {
            "emphasis": "Grounding, nourishing routines",
            "avoid": "Cold, raw, irregular meals",
            "timing": "Warm, cooked meals at regular times"
        }
    
    monitoring = {
        "self_checks": "Quarterly glycemic markers",
        "symptoms": "Monitor for any new symptoms",
        "lifestyle_tracking": "Sleep, movement, and meal consistency"
    }
    
    escalation_flags = []
    if key_answers.get("family_history") == "immediate":
        escalation_flags.append("family_history_immediate")
    
    return {
        "priorities": priorities,
        "actions": actions,
        "monitoring": monitoring,
        "escalation_flags": escalation_flags
    }


def _pre_diabetic_plan(dosha_scores: DoshaScores, key_answers: Dict) -> Dict:
    """
    Pre-diabetic — Pre-Prameha / Early Kapha base plan.
    """
    priorities = [
        "Three structured meals daily with 12–14 hour overnight fasting",
        "Early dinner with plate composition: ½ vegetables, ¼ protein, ¼ whole carbs",
        "Eliminate refined snacks and sugars",
        "30–45 minutes of daily activity with post-meal walks"
    ]
    
    actions = {
        "food": {
            "structure": "Three structured meals daily",
            "fasting": "12-14 hour overnight fast",
            "plate_composition": "½ vegetables, ¼ protein, ¼ whole carbs",
            "eliminate": ["Refined snacks", "Added sugars", "Late night meals"],
            "timing": "Early dinner (2-3 hours before bed)"
        },
        "movement": {
            "frequency": "30-45 minutes daily",
            "types": ["Brisk walking", "Yoga", "Light cardio"],
            "post_meal": "10-15 minute walk after each meal",
            "intensity": "Moderate intensity"
        },
        "lifestyle": {
            "sleep": "7-9 hours nightly",
            "stress_management": "Daily breathwork (5-10 minutes)",
            "routine": "Consistent meal and sleep times"
        }
    }
    
    # Kapha-pacifying modifications
    if dosha_scores.kapha_score in ["moderate", "high", "dominant"]:
        actions["food"]["kapha_pacifying"] = {
            "emphasis": "Warm water sips throughout day",
            "dinner": "Lighter dinner options",
            "spices": "Ginger, cinnamon, black pepper"
        }
    
    monitoring = {
        "self_checks": "Monthly glycemic markers",
        "symptoms": "Monitor thirst, urination, energy levels",
        "lifestyle_tracking": "Meal timing, fasting duration, movement consistency"
    }
    
    escalation_flags = []
    if key_answers.get("sweets_freq") == "frequent":
        escalation_flags.append("frequent_sweets_consumption")
    if key_answers.get("late_night_meals") == "frequently":
        escalation_flags.append("frequent_late_meals")
    
    return {
        "priorities": priorities,
        "actions": actions,
        "monitoring": monitoring,
        "escalation_flags": escalation_flags
    }


def _type2_diabetes_plan(dosha_scores: DoshaScores, key_answers: Dict) -> Dict:
    """
    Type-2 Diabetes — Kapha→Pitta base plan.
    """
    priorities = [
        "Adhere to carb budget, prioritize protein and fiber at each meal",
        "Maintain consistent meal timing; reduce ultra-processed foods",
        "Combine cardio with 2-3 weekly resistance training sessions",
        "Mandatory post-meal walks to manage glucose spikes"
    ]
    
    actions = {
        "food": {
            "structure": "Carb-controlled meals with protein priority",
            "macros": "High protein, high fiber, controlled carbs",
            "timing": "Consistent meal timing, no skipping",
            "eliminate": ["Ultra-processed foods", "Refined carbs", "Added sugars"],
            "portion_control": "Use carb counting or plate method"
        },
        "movement": {
            "frequency": "Daily activity",
            "cardio": "30-45 minutes moderate cardio",
            "strength": "2-3 resistance training sessions weekly",
            "post_meal": "Mandatory 15-20 minute walk after meals",
            "intensity": "Moderate to vigorous"
        },
        "lifestyle": {
            "sleep": "7-9 hours nightly",
            "stress_management": "Daily stress reduction techniques",
            "routine": "Strict meal and medication timing"
        }
    }
    
    # Ayurvedic modifications
    if dosha_scores.kapha_score in ["moderate", "high", "dominant"]:
        actions["ayurvedic"] = {
            "kapha_reducing": {
                "foods": "Light, warm, bitter foods",
                "practices": "Dry sudation (if indicated)",
                "timing": "Lighter dinners"
            }
        }
    
    if dosha_scores.pitta_score in ["moderate", "high", "dominant"]:
        if "ayurvedic" not in actions:
            actions["ayurvedic"] = {}
        actions["ayurvedic"]["pitta_cooling"] = {
            "foods": "Cooling bitters and herbs",
            "practices": "Skin care and cooling practices",
            "signals": "Burning thirst, infections"
        }
    
    if dosha_scores.vata_score in ["moderate", "high", "dominant"]:
        if "ayurvedic" not in actions:
            actions["ayurvedic"] = {}
        actions["ayurvedic"]["vata_nourishing"] = {
            "foods": "Bhaa/rasyana (nourishing/rejuvenating) focus",
            "practices": "Grounding and nourishing routines",
            "signals": "Neuropathy, weight loss"
        }
    
    monitoring = {
        "medical": "Regular lab monitoring and medication adherence",
        "specialized": "Regular foot and eye check cadence",
        "self_checks": "Daily glucose monitoring if prescribed",
        "symptoms": "Monitor for complications and side effects"
    }
    
    escalation_flags = [
        "requires_medical_management",
        "needs_regular_monitoring"
    ]
    
    return {
        "priorities": priorities,
        "actions": actions,
        "monitoring": monitoring,
        "escalation_flags": escalation_flags
    }


def _type1_diabetes_plan(dosha_scores: DoshaScores, key_answers: Dict) -> Dict:
    """
    Type-1 Diabetes — Vata (Madhumeha) base plan.
    """
    priorities = [
        "Strict insulin adherence and hypoglycemia education",
        "Prioritize meal regularity over restriction; balanced macronutrients",
        "Pre-exercise carb strategy to prevent hypoglycemia",
        "Tight integration with endocrinology team"
    ]
    
    actions = {
        "medical": {
            "insulin": "Strict insulin adherence protocol",
            "education": "Hypoglycemia recognition and treatment",
            "monitoring": "Frequent glucose monitoring",
            "emergency": "DKA prevention and recognition"
        },
        "food": {
            "structure": "Regular meals with balanced macronutrients",
            "timing": "Consistent meal timing with insulin",
            "pre_exercise": "Carb strategy before physical activity",
            "emergency": "Always carry fast-acting carbs"
        },
        "movement": {
            "frequency": "Regular physical activity",
            "preparation": "Pre-exercise glucose check and carb adjustment",
            "monitoring": "Monitor glucose during and after exercise",
            "safety": "Exercise with glucose monitoring"
        },
        "lifestyle": {
            "routine": "Very consistent daily schedule",
            "stress_management": "Stress reduction to stabilize glucose",
            "sleep": "Consistent sleep schedule"
        }
    }
    
    # Vata-amana modifications
    if dosha_scores.vata_score in ["moderate", "high", "dominant"]:
        actions["ayurvedic"] = {
            "vata_amana": {
                "practices": "Uncting, warm, routine-based practices",
                "support": "Nerve and skin support",
                "routine": "Gentle daily routines to stabilize Vata"
            }
        }
    
    monitoring = {
        "medical": "Tight integration with endocrinology",
        "glucose": "Frequent glucose monitoring",
        "symptoms": "Vigilance for red-flags (hypoglycemia, DKA risk)",
        "complications": "Regular screening for complications"
    }
    
    escalation_flags = [
        "requires_endocrinology_management",
        "high_risk_condition",
        "needs_continuous_monitoring"
    ]
    
    return {
        "priorities": priorities,
        "actions": actions,
        "monitoring": monitoring,
        "escalation_flags": escalation_flags
    }


def _generate_rationale(category: TriageCategory, dosha_scores: DoshaScores, 
                       severity_score: float, red_flags: List[str]) -> str:
    """Generate rationale for the recommendations."""
    base_rationale = {
        "minimal_risk": "You show minimal glycemic risk factors. Focus on maintaining healthy lifestyle habits and regular monitoring.",
        "pre_diabetic": "Early Kapha patterns suggest pre-diabetic risk. Lifestyle modifications can help prevent progression.",
        "type2_diabetes": "Kapha→Pitta patterns indicate established metabolic changes requiring structured management.",
        "type1_diabetes": "Vata-dominant patterns with severe symptoms suggest Type-1 diabetes requiring immediate medical attention."
    }
    
    rationale = base_rationale.get(category, "Personalized recommendations based on your assessment.")
    
    if red_flags:
        rationale += f" Red flags identified: {', '.join(red_flags)} require clinical evaluation."
    
    if severity_score >= 7.0:
        rationale += " High severity score indicates need for prompt medical attention."
    
    return rationale


def _determine_retake_window(category: TriageCategory, red_flags: List[str]) -> int:
    """Determine retake window based on category and red flags."""
    if category == "type1_diabetes" or red_flags:
        return 7  # Weekly for high-risk cases
    elif category == "type2_diabetes":
        return 14  # Bi-weekly
    elif category == "pre_diabetic":
        return 30  # Monthly
    else:
        return 60  # Quarterly for minimal risk


def recommend(triage_category: TriageCategory, dosha_scores: DoshaScores, 
              key_answers: Dict, red_flags: List[str] = None) -> Dict:
    """
    Generate personalized recommendations based on triage category and dosha scores.
    """
    red_flags = red_flags or []
    
    # Get base plan for category
    if triage_category == "minimal_risk":
        base_plan = _minimal_risk_plan(dosha_scores, key_answers)
    elif triage_category == "pre_diabetic":
        base_plan = _pre_diabetic_plan(dosha_scores, key_answers)
    elif triage_category == "type2_diabetes":
        base_plan = _type2_diabetes_plan(dosha_scores, key_answers)
    elif triage_category == "type1_diabetes":
        base_plan = _type1_diabetes_plan(dosha_scores, key_answers)
    else:
        # Fallback to minimal risk
        base_plan = _minimal_risk_plan(dosha_scores, key_answers)
    
    # Calculate severity score for rationale
    severity_score = 0.0
    if key_answers.get("urine_quality") == "sticky":
        severity_score += 3.0
    if key_answers.get("weight_trend") == "rapid_loss":
        severity_score += 3.0
    if key_answers.get("vision") == "frequent_blur":
        severity_score += 2.5
    if key_answers.get("neuropathy") == "frequent":
        severity_score += 2.5
    if key_answers.get("thirst_freq") == "constant":
        severity_score += 2.0
    if key_answers.get("urination_freq") == "frequent":
        severity_score += 2.0
    
    # Generate rationale
    rationale = _generate_rationale(triage_category, dosha_scores, severity_score, red_flags)
    
    # Determine retake window
    retake_window = _determine_retake_window(triage_category, red_flags)
    
    # Add red flags to escalation flags if not already present
    if red_flags:
        for flag in red_flags:
            if flag not in base_plan["escalation_flags"]:
                base_plan["escalation_flags"].append(flag)
    
    return {
        "priorities": base_plan["priorities"],
        "actions": base_plan["actions"],
        "monitoring": base_plan["monitoring"],
        "escalation_flags": base_plan["escalation_flags"],
        "rationale": rationale,
        "retake_window_days": retake_window,
        "policy_version": POLICY_VERSION
    } 