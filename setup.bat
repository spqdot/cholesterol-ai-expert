@echo off
REM Setup script for Windows - Creates venv and installs dependencies

echo.
echo ===============================================
echo Cholesterol AI Expert - Setup Script
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ===============================================
echo Setup Complete!
echo ===============================================
echo.
echo Next steps:
echo 1. Ensure Ollama is installed and running:
echo    - Download: https://ollama.ai/
echo    - Start: ollama serve
echo.
echo 2. Pull required models:
echo    - ollama pull phi
echo    - ollama pull nomic-embed-text
echo.
echo 3. Place your PDF files in: data\pdfs\
echo.
echo 4. Run the application:
echo    streamlit run main.py
echo.
pause
