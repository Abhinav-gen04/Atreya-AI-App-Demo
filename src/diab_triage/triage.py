from __future__ import annotations

from typing import Dict, List, Tuple
import numpy as np

from .schema import TriageCategory, DoshaScores, TriageResult, DoshaScore


def calculate_dosha_scores(answers: Dict) -> DoshaScores:
    """
    Calculate Ayurvedic dosha scores based on questionnaire responses.
    Returns scores for Kapha, Pitta, and Vata with dominant dosha identification.
    """
    kapha_score = 0
    pitta_score = 0
    vata_score = 0
    
    # Kapha indicators (heaviness, stability, accumulation)
    if answers.get("post_meal_feel") == "heavy":
        kapha_score += 3
    elif answers.get("post_meal_feel") == "sluggish":
        kapha_score += 2
    
    if answers.get("weight_trend") == "stable_gain":
        kapha_score += 3
    
    if answers.get("diet_type") == "carb_processed":
        kapha_score += 2
    
    if answers.get("sweets_freq") == "frequent":
        kapha_score += 2
    
    if answers.get("late_night_meals") == "frequently":
        kapha_score += 2
    
    if answers.get("exercise") == "rare_never":
        kapha_score += 2
    
    if answers.get("sleep_hours") == "7_9":
        kapha_score += 1
    
    # Pitta indicators (heat, intensity, transformation)
    if answers.get("thirst_freq") == "constant":
        pitta_score += 3
    elif answers.get("thirst_freq") == "occasional":
        pitta_score += 1
    
    if answers.get("urination_freq") == "frequent":
        pitta_score += 2
    
    if answers.get("pulse_temp") == "warm":
        pitta_score += 2
    
    if answers.get("reflux") == "frequently":
        pitta_score += 2
    
    if answers.get("stress") == "high":
        pitta_score += 2
    
    if "irritability" in answers.get("emotions", []):
        pitta_score += 2
    
    if answers.get("skin_infections") == "frequent":
        pitta_score += 2
    
    # Vata indicators (movement, irregularity, dryness)
    if answers.get("weight_trend") == "rapid_loss":
        vata_score += 3
    
    if answers.get("routine") == "irregular":
        vata_score += 2
    
    if answers.get("insomnia") == "frequently":
        vata_score += 2
    
    if answers.get("pulse_temp") == "cool_irregular":
        vata_score += 2
    
    if "anxiety" in answers.get("emotions", []):
        vata_score += 2
    
    if answers.get("neuropathy") == "frequent":
        vata_score += 3
    
    if answers.get("energy") == "constant_fatigue":
        vata_score += 2
    
    # Normalize scores to 0-10 scale
    max_possible = 15  # Approximate max score
    kapha_score = min(10, (kapha_score / max_possible) * 10)
    pitta_score = min(10, (pitta_score / max_possible) * 10)
    vata_score = min(10, (vata_score / max_possible) * 10)
    
    # Convert to categorical scores
    def score_to_category(score: float) -> DoshaScore:
        if score >= 7:
            return "dominant"
        elif score >= 5:
            return "high"
        elif score >= 3:
            return "moderate"
        else:
            return "low"
    
    kapha_cat = score_to_category(kapha_score)
    pitta_cat = score_to_category(pitta_score)
    vata_cat = score_to_category(vata_score)
    
    # Determine dominant dosha
    scores = [kapha_score, pitta_score, vata_score]
    max_score = max(scores)
    if max_score >= 7:
        if kapha_score == max_score:
            dominant = "kapha"
        elif pitta_score == max_score:
            dominant = "pitta"
        else:
            dominant = "vata"
    else:
        dominant = "mixed"
    
    return DoshaScores(
        kapha_score=kapha_cat,
        pitta_score=pitta_cat,
        vata_score=vata_cat,
        dominant_dosha=dominant
    )


def calculate_severity_score(answers: Dict) -> float:
    """
    Calculate glycemic severity score based on red-flag indicators.
    Higher score indicates more severe glycemic issues.
    """
    severity = 0.0
    
    # Critical red flags (high severity)
    if answers.get("urine_quality") == "sticky":
        severity += 3.0
    
    if answers.get("weight_trend") == "rapid_loss":
        severity += 3.0
    
    if answers.get("vision") == "frequent_blur":
        severity += 2.5
    
    if answers.get("neuropathy") == "frequent":
        severity += 2.5
    
    # Moderate red flags
    if answers.get("thirst_freq") == "constant":
        severity += 2.0
    
    if answers.get("urination_freq") == "frequent":
        severity += 2.0
    
    if answers.get("skin_infections") == "frequent":
        severity += 1.5
    
    if answers.get("energy") == "constant_fatigue":
        severity += 1.5
    
    # Mild indicators
    if answers.get("appetite") == "inc_sweets":
        severity += 1.0
    
    if answers.get("post_meal_feel") == "sluggish":
        severity += 1.0
    
    if answers.get("family_history") == "immediate":
        severity += 1.0
    
    # Normalize to 0-10 scale
    max_severity = 20.0
    return min(10.0, (severity / max_severity) * 10.0)


def identify_red_flags(answers: Dict) -> List[str]:
    """Identify red flags that require immediate clinical attention."""
    red_flags = []
    
    if answers.get("urine_quality") == "sticky":
        red_flags.append("sticky_urine")
    
    if answers.get("weight_trend") == "rapid_loss":
        red_flags.append("rapid_weight_loss")
    
    if answers.get("vision") == "frequent_blur":
        red_flags.append("frequent_vision_changes")
    
    if answers.get("neuropathy") == "frequent":
        red_flags.append("frequent_neuropathy")
    
    if (answers.get("thirst_freq") == "constant" and 
        answers.get("urination_freq") == "frequent"):
        red_flags.append("excess_thirst_urination")
    
    return red_flags


def determine_triage_category(severity_score: float, dosha_scores: DoshaScores, 
                            red_flags: List[str]) -> Tuple[TriageCategory, float]:
    """
    Determine triage category based on severity score, dosha patterns, and red flags.
    Returns category and confidence score.
    """
    # Type-1 Diabetes indicators (Vata/Madhumeha)
    if (dosha_scores.vata_score in ["high", "dominant"] and 
        severity_score >= 7.0):
        return "type1_diabetes", 0.85
    
    if "rapid_weight_loss" in red_flags and dosha_scores.vata_score in ["moderate", "high", "dominant"]:
        return "type1_diabetes", 0.90
    
    # Type-2 Diabetes indicators (Kapha→Pitta)
    if (dosha_scores.kapha_score in ["high", "dominant"] and 
        dosha_scores.pitta_score in ["moderate", "high", "dominant"] and
        severity_score >= 5.0):
        return "type2_diabetes", 0.80
    
    if severity_score >= 6.0 and dosha_scores.kapha_score in ["moderate", "high", "dominant"]:
        return "type2_diabetes", 0.75
    
    # Pre-diabetic indicators (Early Kapha)
    if (dosha_scores.kapha_score in ["moderate", "high"] and 
        severity_score >= 3.0 and severity_score < 6.0):
        return "pre_diabetic", 0.70
    
    if (dosha_scores.kapha_score in ["moderate", "high"] and 
        len(red_flags) == 0 and severity_score >= 2.0):
        return "pre_diabetic", 0.65
    
    # Minimal Risk (Non-Prameha)
    if severity_score < 3.0 and dosha_scores.kapha_score in ["low", "moderate"]:
        return "minimal_risk", 0.80
    
    # Default fallback
    if severity_score < 4.0:
        return "minimal_risk", 0.60
    elif severity_score < 6.0:
        return "pre_diabetic", 0.55
    else:
        return "type2_diabetes", 0.60


def triage_questionnaire(answers: Dict) -> TriageResult:
    """
    Main triaging function that combines all assessment components.
    """
    # Calculate dosha scores
    dosha_scores = calculate_dosha_scores(answers)
    
    # Calculate severity score
    severity_score = calculate_severity_score(answers)
    
    # Identify red flags
    red_flags = identify_red_flags(answers)
    
    # Determine escalation flags
    escalation_flags = []
    if severity_score >= 7.0:
        escalation_flags.append("high_severity_score")
    if len(red_flags) > 0:
        escalation_flags.append("red_flags_present")
    if dosha_scores.vata_score == "dominant" and severity_score >= 5.0:
        escalation_flags.append("vata_dominant_with_symptoms")
    
    # Determine triage category
    category, confidence = determine_triage_category(severity_score, dosha_scores, red_flags)
    
    return TriageResult(
        category=category,
        confidence=confidence,
        severity_score=severity_score,
        dosha_scores=dosha_scores,
        red_flags=red_flags,
        escalation_flags=escalation_flags
    ) 