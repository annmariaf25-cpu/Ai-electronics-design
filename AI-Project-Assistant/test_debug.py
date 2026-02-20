#!/usr/bin/env python
"""Debug test to see actual API response"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

response = requests.post(
    f"{BASE_URL}/analyze",
    json={"project": "robot"},
    timeout=15
)

print(f"Status Code: {response.status_code}")
print(f"Response Headers: {response.headers}")
print(f"\nFull Response:")
print(response.text[:1000])

if response.status_code == 200:
    data = response.json()
    print(f"\nParsed JSON - Success: {data.get('success')}")
    print(f"Keys in response: {list(data.keys())[:10]}")
else:
    print(f"\nError Response")
    try:
        data = response.json()
        print(f"Error message: {data.get('message')}")
    except:
        print(f"Could not parse JSON error")
