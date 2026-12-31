@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto packages
py -3.12 --version >nul 2>&1
if errorlevel 1 (
  echo Install Python 3.12 for Windows, then double-click Run StayFinder again.
  echo https://www.python.org/downloads/release/python-31210/
  goto failed
)
py -3.12 -m venv .venv || goto failed
:packages
".venv\Scripts\python.exe" -c "import flet, flet_web, openpyxl, supabase" >nul 2>&1
if errorlevel 1 (
  ".venv\Scripts\python.exe" -m pip install "flet[all]==0.28.3" openpyxl supabase || goto failed
)
".venv\Scripts\python.exe" SF283.py || goto failed
exit /b 0
:failed
pause
exit /b 1
