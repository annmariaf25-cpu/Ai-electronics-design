#!/usr/bin/env python
"""
Test optimized HF AI integration after timeout fixes
"""

import requests
import time
import json

def test_ai_integration():
    """Test the optimized HF AI with flan-t5-base model"""
    
    test_cases = [
        "Smart LED controller",
        "IoT temperature sensor with WiFi",
        "Industrial motor controller"
    ]
    
    print("=" * 80)
    print("TESTING OPTIMIZED HUGGING FACE AI INTEGRATION")
    print("=" * 80)
    print("\nOptimizations Applied:")
    print("  ✓ Model: google/flan-t5-base (faster than flan-t5-large)")
    print("  ✓ Prompt: Compact 4-section format")
    print("  ✓ Timeout: 25 seconds with 2 retries")
    print("  ✓ Input: Limited to 300 characters")
    print("  ✓ Response: Max 500 tokens (was 1000)")
    print("\n" + "=" * 80)
    
    for i, project in enumerate(test_cases, 1):
        print(f"\n[TEST {i}] Project: {project}")
        print("-" * 80)
        
        start = time.time()
        try:
            response = requests.post(
                'http://127.0.0.1:5000/analyze',
                json={'project': project},
                timeout=50
            )
            
            elapsed = time.time() - start
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Status: 200 OK (Response time: {elapsed:.2f}s)")
                
                if data.get('ai_powered'):
                    print("✓ AI Analysis: ENABLED")
                    print(f"  - Architecture: {len(data.get('ai_system_architecture', '')) > 0}")
                    print(f"  - Components: {len(data.get('ai_components', '')) > 0}")
                    print(f"  - Cost: {len(data.get('ai_cost_analysis', '')) > 0}")
                    print(f"  - Risks: {len(data.get('ai_risks', '')) > 0}")
                    
                    # Show first AI insight
                    arch = data.get('ai_system_architecture', '')
                    if arch:
                        print(f"\n  Preview of AI Architecture:\n  {arch[:200]}...")
                else:
                    print("⚠ AI Analysis: Disabled (check HUGGINGFACE_API_KEY)")
                    
                print(f"✓ Traditional Features:")
                print(f"  - Components: {data.get('components_count')}")
                print(f"  - Cost: {data.get('total_cost')}")
                print(f"  - Procedures: {data.get('procedure_count')}")
                
            elif response.status_code == 503:
                print(f"⚠ Service Unavailable (503): {response.json().get('message')}")
            else:
                print(f"✗ Error {response.status_code}")
                
        except Exception as e:
            print(f"✗ Request failed: {e}")
    
    print("\n" + "=" * 80)
    print("TEST COMPLETE")
    print("=" * 80)

if __name__ == '__main__':
    test_ai_integration()
