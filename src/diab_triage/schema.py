from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, Field

# Enumerations for questionnaire
Thirst = Literal["normal", "occasional", "constant"]
Urination = Literal["normal", "inc", "frequent"]
UrineQuality = Literal["clear", "cloudy", "sticky"]
Appetite = Literal["normal", "inc_no_sweets", "inc_sweets"]
WeightTrend = Literal["loss", "stable_gain", "rapid_loss"]
Freq3 = Literal["none", "occasional", "frequent"]
Vision = Literal["clear", "occasional_blur", "frequent_blur"]
Energy = Literal["steady", "post_meal_fatigue", "constant_fatigue"]
PulseTemp = Literal["balanced", "warm", "cool_irregular"]
Exercise = Literal["daily", "2_3_week", "rare_never"]
SleepHours = Literal["lt5", "5_7", "7_9"]
Insomnia = Literal["never", "occasionally", "frequently"]
DietType = Literal["balanced", "carb_processed", "protein_heavy"]
Sweets = Literal["rare", "occasional", "frequent"]
PostMealFeel = Literal["energized", "sluggish", "heavy"]
Reflux = Literal["never", "occasionally", "frequently"]
LateMeals = Literal["never", "occasionally", "frequently"]
Stress = Literal["low", "moderate", "high"]
Emotion = Literal["anxiety", "depression", "irritability", "mood_swings"]
StressRelief = Literal["regular", "occasional", "never"]
FamilyHist = Literal["none", "extended", "immediate"]
AyurTemp = Literal["vata_cold", "pitta_warm", "kapha_balanced"]
Routine = Literal["very_consistent", "somewhat", "irregular"]

# New triaging categories
TriageCategory = Literal["minimal_risk", "pre_diabetic", "type2_diabetes", "type1_diabetes"]

# Dosha scores
DoshaScore = Literal["low", "moderate", "high", "dominant"]

from enum import Enum

class YesNo(str, Enum):
    yes = "yes"
    no = "no"

class UrinationSymptom(str, Enum):
    none = "none"
    burning_itching = "burning_itching"   # diabetes-related
    pain = "pain"

class QuestionnaireBase(BaseModel):
    thirst_freq: Thirst
    urination_freq: Urination
    urine_quality: UrineQuality
    appetite: Appetite
    weight_trend: WeightTrend
    skin_infections: Freq3
    neuropathy: Freq3
    vision: Vision
    energy: Energy
    pulse_temp: PulseTemp
    exercise: Exercise
    sleep_hours: SleepHours
    insomnia: Insomnia
    diet_type: DietType
    sweets_freq: Sweets
    post_meal_feel: PostMealFeel
    reflux: Reflux
    late_night_meals: LateMeals
    stress: Stress
    emotions: List[Emotion] = Field(default_factory=list)
    stress_relief: StressRelief
    family_history: FamilyHist
    ayur_temp: AyurTemp
    routine: Routine

    # New primary screening questions
    tired_frequently: YesNo = Field(..., description="Do you feel tired frequently?")
    nervous_anxious: YesNo = Field(..., description="Do you feel nervous or anxious?")
    leg_foot_pain: YesNo = Field(..., description="Do you experience pain in your legs or feet?")

     # Master confirmation question (severity check)
    burning_feet: YesNo = Field(..., description="Do you feel a burning sensation in your feet?")

    # Additional symptom questions (supportive evidence)
    preference_sweets: YesNo = Field(..., description="Do you have a preference for sweets?")
    restlessness: YesNo = Field(..., description="Do you feel restless?")
    easy_exhaustion: YesNo = Field(..., description="Do you get tired or exhausted easily?")
    slow_healing_wounds: YesNo = Field(..., description="Do your wounds heal slowly?")

    # Confirmatory question for diagnosed patients
    urination_symptom: UrinationSymptom = Field(
        ...,
        description="Do you have a burning or itching sensation during urination? (Burning/itching → Diabetes; Pain → Kidney stone/other urinary issue)")
    
    # New primary screening questions prediabetes indicator
    def prediabetes_indicator(self) -> bool:
        return (
            self.tired_frequently == YesNo.yes and
            self.nervous_anxious == YesNo.yes and
            self.leg_foot_pain == YesNo.yes
        )
    # New master screening questions prediabetes indicator
    def severity_indicator(self) -> bool:
        return self.burning_feet == YesNo.yes
    
    # New confirmatory screening questions prediabetes indicator
    def confirmatory_interpretation(self) -> str:
        if self.urination_symptom == UrinationSymptom.burning_itching:
            return "Possible diabetes-related urinary symptom"
        elif self.urination_symptom == UrinationSymptom.pain:
            return "Possible kidney stone or other urinary issue"
        return "No urinary complication reported"

class QuestionnaireTrain(QuestionnaireBase):
    label: int = Field(..., ge=0, le=1)


class DoshaScores(BaseModel):
    kapha_score: DoshaScore
    pitta_score: DoshaScore
    vata_score: DoshaScore
    dominant_dosha: Literal["kapha", "pitta", "vata", "mixed"]


class TriageResult(BaseModel):
    category: TriageCategory
    confidence: float
    severity_score: float
    dosha_scores: DoshaScores
    red_flags: List[str]
    escalation_flags: List[str]


class ScoreResponse(BaseModel):
    probability: float
    risk_band: Literal["low", "moderate", "high"]
    triage_result: TriageResult
    top_drivers: list[dict]
    model_version: str
    calibrated: bool


class RecommendRequest(BaseModel):
    triage_category: TriageCategory
    dosha_scores: DoshaScores
    key_answers: dict
    red_flags: List[str] = Field(default_factory=list)


class RecommendResponse(BaseModel):
    priorities: List[str]
    actions: dict
    monitoring: dict
    escalation_flags: List[str]
    rationale: str
    retake_window_days: int
    policy_version: str 