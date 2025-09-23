"""
Test script to verify all FastAPI endpoints are running successfully through Swagger.
This script tests all endpoints and validates their responses.
"""

import requests
import json
import sys
from typing import Dict, Any

# Test configuration
BASE_URL = "http://localhost:8000"
SWAGGER_URL = f"{BASE_URL}/docs"
OPENAPI_URL = f"{BASE_URL}/openapi.json"

def test_service_health() -> bool:
    """Test if the service is running and accessible."""
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Service is running and accessible")
            print(f"   Health check response: {response.json()}")
            return True
        else:
            print(f"❌ Service returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Service is not accessible: {e}")
        return False

def test_swagger_ui() -> bool:
    """Test if Swagger UI is accessible."""
    try:
        response = requests.get(SWAGGER_URL, timeout=5)
        if response.status_code == 200:
            print("✅ Swagger UI is accessible")
            print(f"   Access URL: {SWAGGER_URL}")
            return True
        else:
            print(f"❌ Swagger UI returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Swagger UI is not accessible: {e}")
        return False

def test_openapi_schema() -> bool:
    """Test if OpenAPI schema is accessible."""
    try:
        response = requests.get(OPENAPI_URL, timeout=5)
        if response.status_code == 200:
            schema = response.json()
            print("✅ OpenAPI schema is accessible")
            print(f"   API Title: {schema.get('info', {}).get('title', 'N/A')}")
            print(f"   API Version: {schema.get('info', {}).get('version', 'N/A')}")
            
            # List available endpoints
            paths = schema.get('paths', {})
            print(f"   Available endpoints: {list(paths.keys())}")
            return True
        else:
            print(f"❌ OpenAPI schema returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ OpenAPI schema is not accessible: {e}")
        return False

def test_version_endpoint() -> bool:
    """Test the version endpoint."""
    try:
        response = requests.get(f"{BASE_URL}/version", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Version endpoint working")
            print(f"   Model version: {data.get('model_version', 'N/A')}")
            print(f"   Policy version: {data.get('policy_version', 'N/A')}")
            print(f"   Thresholds: {data.get('thresholds', {})}")
            return True
        else:
            print(f"❌ Version endpoint returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Version endpoint error: {e}")
        return False

def test_score_endpoint() -> bool:
    """Test the score endpoint with sample data."""
    sample_payload = {
        "thirst_freq": "occasional",
        "urination_freq": "frequent",
        "urine_quality": "cloudy",
        "appetite": "inc_sweets",
        "weight_trend": "rapid_loss",
        "skin_infections": "occasional",
        "neuropathy": "frequent",
        "vision": "frequent_blur",
        "energy": "constant_fatigue",
        "pulse_temp": "warm",
        "exercise": "rare_never",
        "sleep_hours": "lt5",
        "insomnia": "frequently",
        "diet_type": "carb_processed",
        "sweets_freq": "frequent",
        "post_meal_feel": "sluggish",
        "reflux": "occasionally",
        "late_night_meals": "frequently",
        "stress": "high",
        "emotions": ["anxiety", "irritability"],
        "stress_relief": "never",
        "family_history": "immediate",
        "ayur_temp": "kapha_balanced",
        "routine": "irregular",
        "tired_frequently": "yes",
        "nervous_anxious": "no",
        "leg_foot_pain": "yes",
        "burning_feet": "no",
        "preference_sweets": "yes",
        "restlessness": "no",
        "easy_exhaustion": "yes",
        "slow_healing_wounds": "no",
        "urination_symptom": "burning_itching"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/score", 
            json=sample_payload, 
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            print("✅ Score endpoint working")
            print(f"   Probability: {data.get('probability', 'N/A')}")
            print(f"   Risk band: {data.get('risk_band', 'N/A')}")
            print(f"   Triage result: {data.get('triage_result', 'N/A')}")
            print(f"   Top drivers: {data.get('top_drivers', [])}")
            return True
        else:
            print(f"❌ Score endpoint returned status code: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Score endpoint error: {e}")
        return False

def test_recommend_endpoint() -> bool:
    """Test the recommend endpoint with sample data."""
    sample_payload = {
        "triage_category": "type2_diabetes",
        "dosha_scores": {"vata": 0.3, "pitta": 0.4, "kapha": 0.3},
        "key_answers": {
            "exercise": "rare_never",
            "diet_type": "carb_processed",
            "stress": "high"
        },
        "red_flags": ["rapid_weight_loss", "frequent_urination"]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/recommend", 
            json=sample_payload, 
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            print("✅ Recommend endpoint working")
            print(f"   Escalation: {data.get('escalation', 'N/A')}")
            print(f"   Retake window: {data.get('retake_window', 'N/A')}")
            print(f"   Categories: {list(data.get('categories', {}).keys())}")
            return True
        else:
            print(f"❌ Recommend endpoint returned status code: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Recommend endpoint error: {e}")
        return False

def main():
    """Run all endpoint tests."""
    print("🔍 Testing FastAPI Service Endpoints")
    print("=" * 50)
    
    # Test service availability
    if not test_service_health():
        print("\n❌ Service is not running. Please start it with:")
        print("   python -m src.diab_triage.service --config config/config.yaml")
        print("   or")
        print("   make serve")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    
    # Test all endpoints
    tests = [
        ("Swagger UI", test_swagger_ui),
        ("OpenAPI Schema", test_openapi_schema),
        ("Version Endpoint", test_version_endpoint),
        ("Score Endpoint", test_score_endpoint),
        ("Recommend Endpoint", test_recommend_endpoint),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🧪 Testing {test_name}...")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    print("=" * 50)
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All endpoints are working successfully!")
        print(f"🌐 Swagger UI available at: {SWAGGER_URL}")
        print(f"📋 OpenAPI schema at: {OPENAPI_URL}")
    else:
        print("⚠️  Some endpoints failed. Check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
