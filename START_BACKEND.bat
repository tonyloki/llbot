@echo off
REM LLaMA Chatbot Backend Startup Script
cd /d "%~dp0"

REM Find and kill any existing uvicorn processes
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak

REM Start the server
echo Starting LLaMA Chatbot Backend on port 8000...
echo.
echo Backend URL: http://localhost:8000
echo Health Check: http://localhost:8000/health
echo.
echo Press Ctrl+C to stop the server
echo.

python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000

pause
