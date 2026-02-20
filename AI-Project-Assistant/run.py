#!/usr/bin/env python
"""
AI-Based Project Design Assistant - Startup Script
This script sets up and runs the Flask application.
"""

import sys
import subprocess
import os

def main():
    print("=" * 60)
    print("AI-Based Project Design Assistant")
    print("=" * 60)
    print()
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("Error: Python 3.7+ is required")
        print(f"Your version: Python {sys.version}")
        sys.exit(1)
    
    print(f"✓ Python {sys.version.split()[0]} detected")
    
    # Check if Flask is installed
    try:
        import flask
        print(f"✓ Flask {flask.__version__} is installed")
    except ImportError:
        print("✗ Flask is not installed")
        print("\nInstalling Flask...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✓ Dependencies installed successfully")
        except subprocess.CalledProcessError:
            print("Error: Failed to install dependencies")
            sys.exit(1)
    
    print()
    print("=" * 60)
    print("Starting Flask server...")
    print("=" * 60)
    print()
    print("🌐 Open your browser and go to:")
    print("   http://127.0.0.1:5000")
    print()
    print("Available projects:")
    from app import PROJECT_DATABASE
    for i, project in enumerate(PROJECT_DATABASE.keys(), 1):
        print(f"  {i}. {project.title()}")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    # Run the Flask app
    from app import app
    app.run(debug=True, host='127.0.0.1', port=5000)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nServer stopped by user")
        sys.exit(0)
