@echo off
REM AI-Based Project Design Assistant - Startup Script
REM This script installs dependencies and runs the Flask application

echo.
echo ======================================================
echo AI-Based Project Design Assistant
echo ======================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please download Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Installing required dependencies...
pip install -r requirements.txt

echo.
echo ======================================================
echo Starting Flask server...
echo Open your browser and go to: http://127.0.0.1:5000
echo ======================================================
echo.

REM Run the Flask application
python app.py

pause
