# 🚀 Quick Showcase Reference Card

## **One-Command Demo**
```bash
python simple_showcase.py
```

## **What It Shows**
✅ **Four-Category Triage**: Minimal Risk → Pre-diabetic → Type-2 → Type-1  
✅ **Ayurvedic Integration**: Vata/Pitta/Kapha dosha scoring  
✅ **Clinical Safety**: Red flag detection & escalation protocols  
✅ **Personalization**: Dosha-based recommendations  

## **Key Scenarios Demonstrated**

### 🚨 **Type-1 Diabetes (High Risk)**
- **Symptoms**: Constant thirst, sticky urine, rapid weight loss
- **Result**: `type1_diabetes` (confidence: 0.85, severity: 10.00)
- **Red Flags**: 5 detected → Immediate medical attention
- **Retake**: 7 days

### ⚠️ **Type-2 Diabetes (Moderate Risk)**  
- **Symptoms**: Frequent urination, cloudy urine, weight gain
- **Result**: `pre_diabetic` (confidence: 0.55, severity: 4.50)
- **Red Flags**: 1 detected → Clinical review needed
- **Retake**: 7 days (escalated)

### ✅ **Minimal Risk (Prevention)**
- **Symptoms**: Normal patterns, clear urine, stable weight
- **Result**: `minimal_risk` (confidence: 0.80, severity: 0.00)
- **Red Flags**: None
- **Retake**: 60 days

## **Unique Features to Highlight**

🎯 **Innovative Approach**: Traditional ML + Ayurvedic wisdom  
🛡️ **Clinical Safety**: No diagnosis, educational tool only  
📊 **Four-Category Precision**: From wellness to urgent care  
🌿 **Dosha Personalization**: Individual constitution-based recommendations  
⚡ **Production Ready**: FastAPI service with comprehensive testing  

## **Quick Commands**

```bash
# Setup & Train
pip install -e .[dev]
python scripts/simulate_data.py
python -m src.diab_triage.train --config config/config.yaml

# Run Showcase
python simple_showcase.py

# Start API (optional)
python -m src.diab_triage.service --config config/config.yaml

# Individual Tests
python simple_test.py      # Type-1 scenario
python type2_test.py       # Type-2 scenario
```

## **API Endpoints** (if running service)
- `GET /health` - Service status
- `POST /score` - Risk assessment & triage
- `POST /recommend` - Personalized recommendations

## **Performance Metrics**
- **AUROC**: ~0.73-0.75
- **AUPRC**: ~0.72-0.74  
- **Calibration**: Isotonic applied

## **Business Impact**
💡 **Early Detection**: Pre-diabetic identification  
💰 **Cost Savings**: Preventive care focus  
🎯 **Resource Optimization**: Appropriate referral triage  
📈 **Patient Engagement**: Self-management support  

---

**Remember**: Educational screening tool only - not medical diagnosis! 