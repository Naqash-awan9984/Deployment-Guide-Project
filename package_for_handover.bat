@echo off
setlocal

cd /d "%~dp0"

set "ZIP_NAME=Deployment-guide-project-handover.zip"
set "TEMP_DIR=%TEMP%\deployment_guide_handover"

if exist "%TEMP_DIR%" rmdir /s /q "%TEMP_DIR%"
mkdir "%TEMP_DIR%"
mkdir "%TEMP_DIR%\Deployment-guide-project"

echo [INFO] Copying project files...
xcopy /E /I /Y /Q "." "%TEMP_DIR%\Deployment-guide-project" >nul

if exist "%TEMP_DIR%\Deployment-guide-project\.venv" rmdir /s /q "%TEMP_DIR%\Deployment-guide-project\.venv"
if exist "%TEMP_DIR%\Deployment-guide-project\__pycache__" rmdir /s /q "%TEMP_DIR%\Deployment-guide-project\__pycache__"
del /q "%TEMP_DIR%\Deployment-guide-project\streamlit_stdout.log" 2>nul
del /q "%TEMP_DIR%\Deployment-guide-project\streamlit_stderr.log" 2>nul

if exist "%ZIP_NAME%" del /q "%ZIP_NAME%"

echo [INFO] Building zip package...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Compress-Archive -Path '%TEMP_DIR%\Deployment-guide-project\*' -DestinationPath '%CD%\%ZIP_NAME%' -Force"
if errorlevel 1 (
    echo [ERROR] Failed to create zip package.
    pause
    exit /b 1
)

echo [SUCCESS] Package created: %ZIP_NAME%
rmdir /s /q "%TEMP_DIR%"
pause
exit /b 0
