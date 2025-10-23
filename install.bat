@echo off
echo.
echo ============================================
echo   AI Video Agent - Complete Installation
echo ============================================
echo.

REM Step 1: Install dependencies
echo [1/3] Installing Python dependencies...
pip install -q composio-core composio-openai openai flask flask-cors python-dotenv
echo       Done!
echo.

REM Step 2: Create .env if it doesn't exist
if not exist .env (
    echo [2/3] Creating .env file...
    copy .env.example .env
    echo.
    echo       IMPORTANT: Edit .env and add your API keys!
    echo       - Get Composio key from: https://platform.composio.dev/settings
    echo       - Get OpenAI key from: https://platform.openai.com/api-keys
    echo.
    notepad .env
    echo.
) else (
    echo [2/3] .env file already exists
    echo.
)

REM Step 3: Test setup
echo [3/3] Testing setup...
python test_composio.py
echo.

echo ============================================
echo   Installation Complete!
echo ============================================
echo.
echo Next steps:
echo   1. Make sure .env has your API keys
echo   2. Run: start.bat
echo   3. Open index.html in your browser
echo.
pause
