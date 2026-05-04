# Deployment Guide Tool - Team Handover Guide

## 1. What this tool does
This is a Streamlit-based internal tool that helps your deployment team generate structured deployment guides in two formats:
- TXT guide
- DOCX guide

The app collects deployment details, jar/service actions, YAML changes, and support contacts, then builds downloadable guide documents.

## 2. Files included in this package
- `Deployment Guide.py`: Main Streamlit application.
- `footer_config.json`: Header/footer branding and contact configuration.
- `requirements.txt`: Python dependencies.
- `setup_windows.bat`: One-time setup for any new Windows machine.
- `run_deployment_guide.bat`: Starts the app.
- `Open Deployment Guide.vbs`: Double-click launcher.
- `package_for_handover.bat`: Creates a clean ZIP to share with teammates.

## 3. Requirements on target Windows machine
- Windows 10/11
- Python 3.10+ installed
- Internet access for first-time dependency install

## 4. First-time setup (each teammate)
1. Extract the project ZIP to any folder (for example: `D:\Automation\Deployment-guide-project`).
2. Right-click `setup_windows.bat` and run it.
3. Wait until you see `[SUCCESS] Setup completed.`

What setup does:
- Creates local virtual environment in `.venv`
- Upgrades pip
- Installs required packages from `requirements.txt`

## 5. How to run
Choose one option:

### Option A: easiest (double-click)
- Double-click `Open Deployment Guide.vbs`
- Browser opens at `http://localhost:8501`

### Option B: terminal mode
- Run `run_deployment_guide.bat`
- Keep terminal open while app is running
- Press `Ctrl + C` to stop

## 6. How team should use the app
1. Fill **Request Details** tab (requester, environment, server, author/reviewer, support details).
2. In **Jar Details**, add one or more jar sections.
3. Choose deployment mode:
- `systemctl Service`
- `/etc/init.d Link`
4. Optional: add backup names, source artifact path, spring profile.
5. Optional: add YAML changes and screenshots.
6. Go to **Preview & Download**.
7. Enter deployment guide name.
8. Download `.txt` and/or `.docx` files.

## 7. Configuration and branding
Edit `footer_config.json` to change:
- Header text
- Footer organization details
- Contact info
- Colors
- Footer copyright text

## 8. Create shareable handover ZIP
Run `package_for_handover.bat`.

It creates:
- `Deployment-guide-project-handover.zip`

This ZIP automatically excludes:
- `.venv`
- `__pycache__`
- Streamlit log files

## 9. Troubleshooting
### Problem: VBS says virtual environment not found
Fix: run `setup_windows.bat` first.

### Problem: Browser does not open
Fix:
1. Open browser manually and go to `http://localhost:8501`
2. Or run `run_deployment_guide.bat` and check terminal output.

### Problem: Port 8501 already in use
Fix:
1. Stop any old Streamlit process.
2. Re-run `run_deployment_guide.bat`.

### Problem: Python not found during setup
Fix:
1. Install Python from python.org.
2. Re-run setup.

## 10. Support ownership
- Application owner: DevOps Team
- Update points: `Deployment Guide.py`, `footer_config.json`

---
If you need, this can be converted into a fully offline executable (.exe) package in a next step using PyInstaller.