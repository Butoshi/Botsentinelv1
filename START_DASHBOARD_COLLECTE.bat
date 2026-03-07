@echo off
title Dashboard Collecte de Donnees IA
echo ========================================
echo    DASHBOARD - COLLECTE DE DONNEES
echo ========================================
echo.
echo Lancement du serveur web...
echo.
echo Ouvre ton navigateur a: http://localhost:5003
echo.
echo Appuyez sur Ctrl+C pour arreter.
echo ========================================
echo.
cd /d "%~dp0"
start http://localhost:5003
python web_dashboard.py
pause
