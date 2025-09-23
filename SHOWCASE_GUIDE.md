# Ayurveda-Informed Diabetes Triage AI Model - Showcase Guide

## 🎯 Overview

This guide provides comprehensive instructions on how to showcase your **Ayurveda-informed Diabetes Triage AI Model**. This innovative system combines traditional machine learning with Ayurvedic principles to provide personalized diabetes risk assessment and recommendations.

## 🌟 What Makes This Model Special

### **Innovative Approach**
- **Four-Category Triage System**: Precise classification from minimal risk to urgent care
- **Ayurvedic Integration**: Dosha-based personalization (Vata/Pitta/Kapha)
- **Clinical Safety**: Comprehensive guardrails and escalation protocols
- **Educational Focus**: Wellness support without medical diagnosis

### **Technical Excellence**
- **Production Ready**: FastAPI service with comprehensive testing
- **Scalable Architecture**: Modular design with clear separation of concerns
- **Explainable AI**: SHAP-based feature importance and clear rationale
- **Clinical Compliance**: No lab-value leakage, questionnaire-only inputs

## 📋 Step-by-Step Showcase Instructions

### **Step 1: Environment Setup**

```bash
# Navigate to project directory
cd "path/to/Atreya AI Model"

# Install dependencies
python -m pip install -U pip
pip install -e .[dev]

# Generate sample data
python scripts/simulate_data.py

# Train the model
python -m src.diab_triage.train --config config/config.yaml

# Evaluate and generate metrics
python -m src.diab_triage.evaluate --config config/config.yaml
```

### **Step 2: Run the Comprehensive Showcase**

```bash
# Run the main showcase script
python simple_showcase.py
```

This will demonstrate:
- **Model Overview**: Capabilities and features
- **Type-1 Diabetes Scenario**: High-risk case with red flags
- **Type-2 Diabetes Scenario**: Moderate-risk case with lifestyle factors
- **Minimal Risk Scenario**: Low-risk case with prevention focus

### **Step 3: Start the API Service (Optional)**

```bash
# Start the FastAPI service
python -m src.diab_triage.service --config config/config.yaml
```

The API will be available at `http://localhost:8000` with endpoints:
- `GET /health` - Service health check
- `GET /version` - Model and policy versions
- `POST /score` - Risk assessment and triage
- `POST /recommend` - Personalized recommendations

### **Step 2.5: Use Ready-Made Example Requests**

We’ve added four curated example payloads:

- `examples/requests/minimal.json` → minimal_risk
- `examples/requests/prediabetic.json` → pre_diabetic
- `examples/requests/type2.json` → type2_diabetes
- `examples/requests/type1.json` → type1_diabetes

Run them against the API:

```bash
python scripts/run_examples.py
```

Or manually (PowerShell):

```powershell
Invoke-RestMethod http://localhost:8000/score -Method POST -ContentType 'application/json' -Body (Get-Content .\examples\requests\minimal.json -Raw)
```

### **Step 4: Run Individual Test Scenarios**

```bash
# Test Type-1 diabetes scenario
python simple_test.py

# Test Type-2 diabetes scenario  
python type2_test.py

# Run comprehensive tests
python test_new_triage.py
```

## 🎭 Showcase Scenarios

### **Scenario 1: Type-1 Diabetes (High Risk)**

**Patient Profile:**
- Constant thirst and frequent urination
- Sticky urine quality
- Rapid weight loss
- Frequent vision changes and neuropathy
- Vata-dominant constitution

**Expected Results:**
- **Category**: `type1_diabetes`
- **Confidence**: 0.85
- **Severity Score**: 10.00
- **Red Flags**: 5 detected (sticky_urine, rapid_weight_loss, etc.)
- **Escalation**: Immediate medical attention required
- **Retake Window**: 7 days

**Key Features Demonstrated:**
- Red flag detection
- Escalation protocols
- Urgent care recommendations
- Clinical safety mechanisms

### **Scenario 2: Type-2 Diabetes (Moderate Risk)**

**Patient Profile:**
- Constant thirst and frequent urination
- Cloudy urine quality
- Stable weight gain
- Occasional neuropathy and vision issues
- Kapha-dominant constitution

**Expected Results:**
- **Category**: `pre_diabetic` (with escalation due to red flags)
- **Confidence**: 0.55
- **Severity Score**: 4.50
- **Red Flags**: 1 detected (excess_thirst_urination)
- **Retake Window**: 7 days (escalated due to red flags)

**Key Features Demonstrated:**
- Moderate risk assessment
- Lifestyle-based recommendations
- Ayurvedic personalization
- Monitoring guidance

### **Scenario 3: Minimal Risk (Prevention Focus)**

**Patient Profile:**
- Normal thirst and urination patterns
- Clear urine quality
- Stable weight
- Good energy levels
- Balanced constitution

**Expected Results:**
- **Category**: `minimal_risk`
- **Confidence**: 0.80
- **Severity Score**: 0.00
- **Red Flags**: None
- **Retake Window**: 60 days

**Key Features Demonstrated:**
- Prevention-focused recommendations
- Lifestyle maintenance guidance
- Quarterly monitoring schedule
- Wellness support approach

## 🔍 Key Features to Highlight

### **1. Four-Category Triage System**

```python
# Categories with Ayurvedic mapping
- minimal_risk (Non-Prameha)
- pre_diabetic (Pre-Prameha/Early Kapha)  
- type2_diabetes (Kapha→Pitta)
- type1_diabetes (Vata/Madhumeha)
```

### **2. Ayurvedic Dosha Integration**

```python
# Dosha scoring system
- Kapha (Earth + Water): Heaviness, stability, accumulation
- Pitta (Fire + Water): Heat, intensity, transformation  
- Vata (Air + Ether): Movement, irregularity, dryness
```

### **3. Clinical Safety Features**

```python
# Red flag detection
- Sticky urine → Immediate clinical review
- Rapid weight loss → Urgent medical attention
- Frequent vision changes → Ophthalmology referral
- Frequent neuropathy → Neurology evaluation
- Excess thirst with frequent urination → Endocrine workup
```

### **4. Personalized Recommendations**

```python
# Category-specific plans
- Priorities: Key lifestyle and Ayurvedic actions
- Actions: Detailed food, movement, and routine recommendations
- Monitoring: Self-checks, lab schedules, symptom tracking
- Escalation flags: Clinical review triggers
- Rationale: Clear explanation for auditability
```

## 📊 Model Performance Metrics

After running the evaluation, you can showcase:

```bash
# View performance metrics
cat reports/metrics.json
```

**Typical Performance:**
- **AUROC**: ~0.73-0.75
- **AUPRC**: ~0.72-0.74
- **Brier Score**: ~0.20-0.22
- **Calibration**: Isotonic calibration applied

## 🚀 Advanced Showcase Options

### **1. API Integration Demo**

```python
import requests

# Test the scoring endpoint
response = requests.post("http://localhost:8000/score", json=patient_data)
result = response.json()
print(f"Risk Category: {result['triage_result']['category']}")
print(f"Severity Score: {result['triage_result']['severity_score']}")
```

### **2. Custom Patient Scenarios**

Create custom patient profiles to demonstrate specific features:

```python
# Example: Pitta-dominant patient with stress
custom_answers = {
    "thirst_freq": "frequent",
    "urination_freq": "frequent", 
    "urine_quality": "cloudy",
    "stress": "high",
    "emotions": ["irritability", "anger"],
    "ayur_temp": "pitta_warm",
    # ... other symptoms
}
```

### **3. Batch Processing Demo**

```python
# Process multiple patients
patients = [patient1_data, patient2_data, patient3_data]
results = []

for patient in patients:
    triage_result = triage_questionnaire(patient)
    results.append(triage_result)
```

## 📈 Business Impact Demonstration

### **Healthcare Integration**
- **Screening Efficiency**: Automated risk assessment
- **Personalization**: Dosha-based recommendations
- **Clinical Safety**: Red flag detection and escalation
- **Patient Engagement**: Educational wellness support

### **Cost Benefits**
- **Early Detection**: Pre-diabetic identification
- **Preventive Care**: Lifestyle intervention focus
- **Resource Optimization**: Appropriate referral triage
- **Patient Education**: Self-management support

## 🎯 Presentation Tips

### **1. Start with the Problem**
- Diabetes prevalence and impact
- Current screening limitations
- Need for personalized approaches

### **2. Introduce the Solution**
- Ayurvedic wisdom + modern AI
- Four-category precision
- Clinical safety focus

### **3. Demonstrate Live**
- Run the showcase script
- Show real patient scenarios
- Highlight key differentiators

### **4. Discuss Impact**
- Healthcare integration potential
- Patient outcomes improvement
- Cost-effectiveness benefits

## 🔧 Troubleshooting

### **Common Issues:**

1. **Import Errors**: Ensure virtual environment is activated
2. **Model Not Found**: Run training step first
3. **API Connection**: Check if service is running on correct port
4. **Data Issues**: Regenerate sample data if needed

### **Debug Commands:**

```bash
# Check environment
python -c "import src.diab_triage; print('Import successful')"

# Verify model files
ls models/

# Test individual components
python -c "from src.diab_triage.triage import triage_questionnaire; print('Triage module OK')"
```

## 📞 Support and Next Steps

### **Immediate Actions:**
1. Run the showcase script
2. Demonstrate key scenarios
3. Highlight unique features
4. Discuss integration potential

### **Future Enhancements:**
- Clinical validation studies
- Healthcare system integration
- Mobile app development
- Additional condition expansion

---

**Remember**: This is an educational screening tool, not a medical diagnostic system. Always emphasize the clinical safety features and the importance of professional medical consultation for actual diagnosis and treatment. 