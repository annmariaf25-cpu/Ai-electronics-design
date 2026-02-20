@echo off
REM Start the Flask application with virtual environment Python

setlocal enabledelayedexpansion

set PYTHON="C:\Users\ANN MARIA\OneDrive\Desktop\yyyuuuu\.venv\Scripts\python.exe"
set APP_DIR=C:\Users\ANN MARIA\OneDrive\Desktop\yyyuuuu\AI-Project-Assistant

echo.
echo ======================================================
echo AI-Based Project Design Assistant
echo ======================================================
echo.

cd /d "%APP_DIR%"

echo Installing Flask...
%PYTHON% -m pip install Flask --quiet

echo.
echo Starting Flask server...
echo.
echo Open your browser and go to: http://127.0.0.1:5000
echo.
echo ======================================================
echo.

%PYTHON% app.py

pause
