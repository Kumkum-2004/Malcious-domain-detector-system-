@echo off
title MDDS - Setup
color 0B

echo.
echo  =====================================================
echo   MDDS - Malicious Domain Detection System
echo   MCA Final Year Project - Setup Script
echo  =====================================================
echo.

echo  [1/3]  Installing Python packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo  ERROR: pip install failed.
    echo  Make sure Python is installed: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo  [2/3]  Generating training dataset...
python generate_dataset.py
if errorlevel 1 ( echo  ERROR: Dataset generation failed. & pause & exit /b 1 )

echo.
echo  [3/3]  Training ML model (takes ~30 seconds)...
python backend\train.py
if errorlevel 1 ( echo  ERROR: Training failed. & pause & exit /b 1 )

echo.
echo  =====================================================
echo   Setup complete!
echo.
echo   NOW DO THIS:
echo   1. Run:  python backend\app.py
echo   2. Open: frontend\index.html  in your browser
echo  =====================================================
echo.
pause
