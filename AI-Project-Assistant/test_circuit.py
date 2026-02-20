#!/usr/bin/env python3
"""Check circuit connections format."""

from app import app
import json

with app.test_client() as client:
    response = client.post('/analyze', json={'project': 'Smart LED display'})
    data = response.get_json()
    
    print("Circuit Connections Type:", type(data.get('circuit_connections')))
    print("Circuit Connections:")
    print(json.dumps(data.get('circuit_connections'), indent=2))
