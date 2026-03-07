@echo off
title Bot Collecte de Donnees IA
echo ========================================
echo    COLLECTE DE DONNEES POUR L'IA
echo ========================================
echo.
echo Ce bot collecte les donnees des tokens pour
echo ameliorer les modeles d'intelligence artificielle.
echo.
echo Laissez tourner pendant plusieurs heures pour
echo collecter suffisamment de donnees.
echo.
echo Appuyez sur Ctrl+C pour arreter.
echo ========================================
echo.
cd /d "%~dp0"
python -u pattern_discovery_bot.py
pause
