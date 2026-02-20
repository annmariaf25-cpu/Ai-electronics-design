#!/usr/bin/env python3
"""Test script to verify the fix for dynamic project generation."""

from app import generate_custom_project

# Test 1: LED blinking circuit
print('TEST 1: LED Blinking Circuit')
result = generate_custom_project('LED blinking circuit')
print(f'Type: {result["type"]}')
print(f'Components: {[c["name"] for c in result["components"][:3]]}')
print()

# Test 2: Temperature monitoring
print('TEST 2: Temperature Monitoring System')
result2 = generate_custom_project('Temperature monitoring system')
print(f'Type: {result2["type"]}')
print(f'Components: {[c["name"] for c in result2["components"][:3]]}')
print()

# Test 3: Wireless robot
print('TEST 3: Wireless Robot')
result3 = generate_custom_project('Wireless robot movement')
print(f'Type: {result3["type"]}')
print(f'Components: {[c["name"] for c in result3["components"][:3]]}')
print()

# Test 4: Check that different projects have different components
print('TEST 4: Verify Different Projects Generate Different Output')
components1 = [c["name"] for c in result["components"]]
components2 = [c["name"] for c in result2["components"]]
print(f'LED circuit has {len(components1)} components')
print(f'Temperature system has {len(components2)} components')
print(f'Are they different? {set(components1) != set(components2)}')
