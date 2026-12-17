@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe host.py backup
if errorlevel 1 pause
pause
