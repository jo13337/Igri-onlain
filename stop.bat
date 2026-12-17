@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe host.py stop
if errorlevel 1 pause
