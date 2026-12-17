@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe host.py restart
if errorlevel 1 pause
