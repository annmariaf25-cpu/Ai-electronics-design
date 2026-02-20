#!/usr/bin/env python
"""Quick test of the restored website behavior"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

# Test 1: Single-word input
print("=" * 60)
print("TEST 1: Single-word input 'robot'")
print("=" * 60)

response = requests.post(
    f"{BASE_URL}/analyze",
    json={"project": "robot"},
    timeout=15
)

if response.status_code == 200:
    data = response.json()
    print(f"✓ Request successful (200)")
    print(f"✓ Success flag: {data.get('success')}")
    
    sections = [
        ('System Architecture', 'ai_system_architecture'),
        ('Industrial Cost', 'ai_cost_analysis'),
        ('Components', 'ai_components'),
        ('Manufacturing', 'ai_manufacturing'),
        ('Risks', 'ai_risks'),
        ('Circuit Diagram', 'ai_circuit_diagram'),
        ('PCB Inspection', 'ai_pcb_inspection'),
        ('Optimization', 'ai_optimization')
    ]
    
    print("\n7 MAIN SECTIONS CHECK:")
    for section_name, key in sections[:7]:
        has_data = bool(data.get(key))
        status = "✓" if has_data else "✗"
        print(f"  {status} {section_name}: {has_data}")
    
    print(f"\n  (Optional) PCB Inspection: {bool(data.get('ai_pcb_inspection'))}")
    
    # Sample content from architecture section
    arch = data.get('ai_system_architecture', '')
    if arch:
        print(f"\nSample architecture (first 150 chars):")
        print(f"  {arch[:150]}...")
else:
    print(f"✗ Request failed with status {response.status_code}")

# Test 2: Fallback test (if needed, this can be simulated)
print("\n" + "=" * 60)
print("TEST 2: Another single-word input 'dustbin'")
print("=" * 60)

response = requests.post(
    f"{BASE_URL}/analyze",
    json={"project": "dustbin"},
    timeout=15
)

if response.status_code == 200:
    data = response.json()
    print(f"✓ Request successful")
    print(f"✓ Has all 7 sections: {all(data.get(key) for _, key in sections[:7])}")
else:
    print(f"✗ Request failed")

print("\n" + "=" * 60)
print("RESTORATION TEST COMPLETE")
print("=" * 60)
