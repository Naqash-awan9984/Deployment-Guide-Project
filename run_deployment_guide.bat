@echo off
setlocal

cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo [ERROR] Virtual environment not found.
    echo Run setup_windows.bat first.
    pause
    exit /b 1
)

echo Starting Deployment Guide on http://localhost:8501
echo Press Ctrl+C in this window to stop the app.
echo.

".venv\Scripts\python.exe" -m streamlit run "Deployment Guide.py" --server.port 8501 --browser.gatherUsageStats false

exit /b %errorlevel%
