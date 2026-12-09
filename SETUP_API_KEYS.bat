@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (python launch.py --setup) else (py -3 launch.py --setup)
pause
