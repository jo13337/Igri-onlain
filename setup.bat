@echo off
cd /d "%~dp0"
if exist .venv\Scripts\python.exe goto deps
py -3 -m venv .venv || python -m venv .venv || exit /b 1
:deps
.venv\Scripts\python.exe -m pip install -r requirements.txt || exit /b 1
.venv\Scripts\python.exe -c "import server" || exit /b 1
echo Ready. To create Owner run .venv\Scripts\python.exe create_admin.py
pause
