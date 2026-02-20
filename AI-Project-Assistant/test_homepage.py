#!/usr/bin/env python
"""Test that the website home page loads correctly"""
import requests

BASE_URL = "http://127.0.0.1:5000"

response = requests.get(BASE_URL, timeout=10)

print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    html = response.text
    print("✓ Home page loads successfully")
    
    # Check for key elements
    checks = [
        ("Title", "Electronic System Architecture" in html),
        ("Input field", 'id="projectInput"' in html),
        ("Analyze button", 'onclick="analyzeProject()"' in html),
        ("No search bar", 'id="searchBar"' not in html),
        ("Architecture section", 'id="architectureDisplay"' in html),
        ("Cost section", 'id="costDisplay"' in html),
        ("Manufacturing section", 'id="manufacturingDisplay"' in html),
        ("Risk section", 'id="riskDisplay"' in html),
        ("Circuit section", 'id="circuitDiagramDisplay"' in html),
        ("Optimization section", 'id="optimizationResults"' in html),
        ("PCB section hidden", 'id="pcbInspectionPanel"' in html and 'hidden' in html[html.find('id="pcbInspectionPanel"')-50:html.find('id="pcbInspectionPanel"')+50]),
    ]
    
    print("\nPage Structure Verification:")
    for check_name, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {check_name}: {result}")
    
    if all(result for _, result in checks):
        print("\n✓ All checks passed - Website fully restored!")
    else:
        print("\n✗ Some checks failed - Please review")
else:
    print(f"✗ Failed to load home page (status {response.status_code})")
