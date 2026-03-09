@echo off
REM Setup and run ASL Classifier

echo.
echo ===============================================
echo ASL Classifier Setup and Execution
echo ===============================================
echo.

REM Check if Python 3.10 is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.10 from https://www.python.org
    pause
    exit /b 1
)

echo Checking Python version...
python --version

REM Run setup
echo.
echo Running environment setup...
python setup_env.py

if errorlevel 1 (
    echo Setup failed!
    pause
    exit /b 1
)

echo.
echo ===============================================
echo Setup completed. Starting ASL Classifier...
echo ===============================================
echo.

REM Run the classifier
call venv\Scripts\activate.bat
python asl_classifier.py

pause
