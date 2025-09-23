# Diabetes Triage System v2.0

## Overview

This updated diabetes triaging system implements a comprehensive four-category classification system based on Ayurvedic principles and modern medical understanding. The system provides personalized lifestyle and Ayurvedic recommendations while maintaining strict clinical guardrails.

## Key Features

### 1. Four-Category Triage System

The system categorizes individuals into four distinct risk categories:

1. **Minimal Risk (Non-Prameha)**
   - Low glycemic risk factors
   - Focus on maintenance and prevention
   - Quarterly monitoring recommended

2. **Pre-diabetic (Pre-Prameha/Early Kapha)**
   - Early Kapha patterns indicating pre-diabetic risk
   - Lifestyle modifications to prevent progression
   - Monthly monitoring recommended

3. **Type-2 Diabetes (Kapha→Pitta)**
   - Established metabolic changes
   - Structured management with medical oversight
   - Bi-weekly monitoring recommended

4. **Type-1 Diabetes (Vata/Madhumeha)**
   - Vata-dominant patterns with severe symptoms
   - Requires immediate medical attention
   - Weekly monitoring recommended

### 2. Ayurvedic Dosha Scoring

The system calculates individual dosha scores (Kapha, Pitta, Vata) based on questionnaire responses:

- **Kapha indicators**: Heaviness, stability, accumulation
- **Pitta indicators**: Heat, intensity, transformation  
- **Vata indicators**: Movement, irregularity, dryness

### 3. Severity Assessment

A comprehensive severity scoring system evaluates:
- Critical red flags (sticky urine, rapid weight loss)
- Moderate indicators (constant thirst, frequent urination)
- Mild risk factors (sweet cravings, post-meal fatigue)

### 4. Personalized Recommendations

Each category includes:
- **Priorities**: Key lifestyle and Ayurvedic actions
- **Actions**: Specific food, movement, and routine recommendations
- **Monitoring**: Self-checks, lab schedules, symptom tracking
- **Escalation Flags**: Triggers for clinical review
- **Rationale**: Clear explanation for auditability

## API Endpoints

### POST /score
Assesses questionnaire responses and returns triage results.

**Request:**
```json
{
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
```

**Response:**
```json
{
  "probability": 0.15,
  "risk_band": "low",
  "triage_result": {
    "category": "minimal_risk",
    "confidence": 0.80,
    "severity_score": 1.5,
    "dosha_scores": {
      "kapha_score": "moderate",
      "pitta_score": "low",
      "vata_score": "low",
      "dominant_dosha": "kapha"
    },
    "red_flags": [],
    "escalation_flags": []
  },
  "top_drivers": [...],
  "model_version": "triage_v2",
  "calibrated": true
}
```

### POST /recommend
Generates personalized recommendations based on triage category.

**Request:**
```json
{
  "triage_category": "minimal_risk",
  "dosha_scores": {
    "kapha_score": "moderate",
    "pitta_score": "low",
    "vata_score": "low",
    "dominant_dosha": "kapha"
  },
  "key_answers": {...},
  "red_flags": []
}
```

**Response:**
```json
{
  "priorities": [
    "Maintain 7–9 hours of sleep",
    "Engage in daily movement (walking, yoga)",
    "Follow balanced plate: ½ vegetables, ¼ protein, ¼ whole carbs",
    "Perform quarterly self-checks for glycemic markers"
  ],
  "actions": {
    "food": {
      "structure": "Three balanced meals daily",
      "plate_composition": "½ vegetables, ¼ protein, ¼ whole carbs",
      "timing": "Regular meal times, avoid late night eating",
      "dosha_modifications": {
        "kapha": {
          "emphasis": "Light, warm, bitter/astringent foods",
          "avoid": "Heavy, cold, sweet foods",
          "timing": "Lighter dinner, early dinner"
        }
      }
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
  },
  "monitoring": {
    "self_checks": "Quarterly glycemic markers",
    "symptoms": "Monitor for any new symptoms",
    "lifestyle_tracking": "Sleep, movement, and meal consistency"
  },
  "escalation_flags": [],
  "rationale": "You show minimal glycemic risk factors. Focus on maintaining healthy lifestyle habits and regular monitoring.",
  "retake_window_days": 60,
  "policy_version": "recommend_v2"
}
```

## Clinical Guardrails

### Safety Features
- **No Diagnosis**: The system does not diagnose diabetes
- **No Medication Prescription**: Does not prescribe medications or herbal doses
- **Escalation Flags**: Identifies cases requiring clinical review
- **Red Flag Detection**: Alerts for urgent clinical attention

### Red Flags
- Sticky urine
- Rapid unexplained weight loss
- Frequent vision changes
- Frequent neuropathy
- Excess thirst with frequent urination

### Escalation Triggers
- High severity scores (≥7.0)
- Presence of red flags
- Vata-dominant patterns with symptoms
- Type-1 diabetes indicators

## Installation and Usage

### Prerequisites
- Python 3.8+
- Required packages: see `pyproject.toml`

### Installation
```bash
pip install -e .
```

### Running the Service
```bash
python -m src.diab_triage.service --config config/config.yaml
```

### Testing the System
```bash
python test_new_triage.py
```

## Configuration

The system is configured via `config/config.yaml`:

```yaml
model:
  algorithm: "logreg"
  class_weight: "balanced"
  max_iter: 2000
  l1_ratio: 0.5
  C: 1.0

calibration:
  enabled: true
  method: "isotonic"
  cv: 5

thresholds:
  high: 0.50
  moderate: 0.25

paths:
  data: "data/responses.jsonl"
  artifacts_dir: "models/"
  reports_dir: "reports/"

explainability:
  shap_top_k: 3
  background_size: 256

service:
  host: "0.0.0.0"
  port: 8000
  workers: 1
  reload: false

random_state: 42

version:
  model_version: "triage_v2"
  policy_version: "recommend_v2"
```

## Ayurvedic Integration

### Dosha-Based Personalization

The system incorporates Ayurvedic principles through:

1. **Kapha-Pacifying**: Light, warm, bitter foods; increased movement
2. **Pitta-Cooling**: Cooling foods and herbs; regular meal timing
3. **Vata-Grounding**: Warm, nourishing foods; consistent routines

### Seasonal Considerations
- Adapts recommendations based on dosha imbalances
- Considers individual constitution (Prakriti)
- Incorporates lifestyle modifications for dosha balance

## Monitoring and Follow-up

### Retake Windows
- **Minimal Risk**: 60 days (quarterly)
- **Pre-diabetic**: 30 days (monthly)
- **Type-2 Diabetes**: 14 days (bi-weekly)
- **Type-1 Diabetes**: 7 days (weekly)

### Self-Monitoring
- Glycemic markers tracking
- Symptom monitoring
- Lifestyle adherence tracking
- Red flag awareness

## Future Enhancements

Planned improvements include:
- Pregnancy considerations
- Ketone monitoring integration
- Steroid use impact assessment
- Enhanced seasonal adjustments
- Machine learning model refinement

## Support and Documentation

For technical support or questions about the triaging system, please refer to the code documentation or contact the development team.

## Version History

- **v2.0**: Four-category triaging with Ayurvedic integration
- **v1.0**: Original three-category risk assessment 