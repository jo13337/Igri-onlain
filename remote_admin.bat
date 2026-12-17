@echo off
chcp 65001 > nul
cd /d "%~dp0"
.venv314\Scripts\python.exe remote_admin.py
pause
