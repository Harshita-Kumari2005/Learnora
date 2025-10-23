@echo off
echo.
echo ========================================
echo   AI Video Agent - Quick Start
echo ========================================
echo.

REM Check if .env exists
if not exist .env (
    echo [!] .env file not found!
    echo [*] Creating .env from template...
    copy .env.example .env
    echo.
    echo [!] Please edit .env and add your API keys:
    echo     - COMPOSIO_API_KEY
    echo     - OPENAI_API_KEY
    echo.
    echo Then run this script again.
    pause
    exit /b 1
)

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [!] Python is not installed or not in PATH
    echo [*] Please install Python 3.10+ from https://python.org
    pause
    exit /b 1
)

echo [*] Python found!
echo.

REM Check if requirements are installed
echo [*] Checking dependencies...
pip show composio-core >nul 2>&1
if errorlevel 1 (
    echo [*] Installing dependencies...
    pip install -r requirements.txt
    echo.
)

echo [*] Running setup test...
python test_composio.py
echo.

echo ========================================
echo   Starting Backend Server
echo ========================================
echo.
echo [*] Backend will start on http://localhost:5000
echo [*] Press Ctrl+C to stop the server
echo.
echo [*] Open index.html in your browser to use the app
echo.

python backend.py
