@echo off
echo ========================================
echo    Aircraft Chat System - Startup
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

echo Checking dependencies...
python -c "import requests" >nul 2>&1
if errorlevel 1 (
    echo Installing requests library...
    pip install requests
)

echo.
echo Starting Aircraft Chat System...
echo.
echo Access the chat interface at: http://localhost:8069/aircraft/chat
echo.
echo Press Ctrl+C to stop the server
echo.

python start_server.py

pause
