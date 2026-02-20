"""
Test Hugging Face AI integration
Verify the HF API is connected and working
"""

import requests
import json
import os

# Test with a simple project request
test_project = "Smart LED Controller with WiFi"

print("=" * 60)
print("TESTING HUGGING FACE AI INTEGRATION")
print("=" * 60)
print(f"\nTest Project: {test_project}\n")

try:
    response = requests.post(
        'http://127.0.0.1:5000/analyze',
        json={'project': test_project},
        timeout=45
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        print("\n✓ SUCCESS: API returned 200")
        print(f"\nResponse Keys: {list(data.keys())}")
        
        # Check if AI powered
        if data.get('ai_powered'):
            print("\n✓ AI-POWERED ANALYSIS ACTIVE")
            print(f"\nAI System Architecture:\n{data.get('ai_system_architecture', 'N/A')[:500]}...")
            print(f"\nAI Components:\n{data.get('ai_components', 'N/A')[:500]}...")
            print(f"\nAI Cost Analysis:\n{data.get('ai_cost_analysis', 'N/A')[:500]}...")
        else:
            print("\n✗ AI analysis not enabled or HF API key missing")
            
        # Show traditional features still work
        print(f"\n✓ Components Count: {data.get('components_count')}")
        print(f"✓ Total Cost: {data.get('total_cost')}")
        print(f"✓ Project Type: {data.get('project_type')}")
        
    elif response.status_code == 503:
        data = response.json()
        print(f"\n✗ ERROR 503 (Service Unavailable):")
        print(f"Message: {data.get('message')}")
        print("\nThis likely means HUGGINGFACE_API_KEY is not set or invalid.")
        print("Set it in .env file or as environment variable.")
    else:
        print(f"\n✗ ERROR {response.status_code}")
        print(f"Response: {response.text[:500]}")
        
except requests.exceptions.Timeout:
    print("✗ Request timed out - server may be slow or not responding")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "=" * 60)
