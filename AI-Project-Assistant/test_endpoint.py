#!/usr/bin/env python3
"""Test the analyze endpoint."""

from app import app
import traceback
import json

with app.test_client() as client:
    try:
        response = client.post('/analyze', json={'project': 'Smart LED display'}, content_type='application/json')
        print('Status Code:', response.status_code)
        data = response.get_json()
        print('Response Keys:', list(data.keys()) if isinstance(data, dict) else type(data))
        if response.status_code != 200:
            print('Error Response:', data)
        else:
            print('Success! Project analyzed.')
            print('Project:', data.get('project_name'))
            print('Components:', len(data.get('components', [])))
    except Exception as e:
        print('ERROR:')
        traceback.print_exc()
