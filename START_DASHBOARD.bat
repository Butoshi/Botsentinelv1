@echo off
title Sentinel Bot - Dashboard
echo ========================================
echo    SENTINEL BOT - DASHBOARD WEB
echo ========================================
echo.
echo Starting dashboard server...
echo.
cd /d "%~dp0"
start http://localhost:5000
python dashboard.py
pause
