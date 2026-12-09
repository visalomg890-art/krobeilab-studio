@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (python launch.py --forget) else (py -3 launch.py --forget)
pause
