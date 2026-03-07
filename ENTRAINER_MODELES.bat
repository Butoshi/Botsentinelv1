@echo off
title Entrainement des Modeles IA
echo ========================================
echo    ENTRAINEMENT DES MODELES IA
echo ========================================
echo.
echo Ce script va entrainer les modeles XGBoost
echo avec vos donnees collectees.
echo.
cd /d "%~dp0"

echo Entrainement en cours...
echo (Cela peut prendre quelques minutes)
echo.
python train_models.py
echo.

echo ========================================
echo    ENTRAINEMENT TERMINE!
echo ========================================
echo.
echo Nouveaux modeles crees:
echo   - model_10s.pkl (prediction @ 10s)
echo   - model_15s.pkl (prediction @ 15s)
echo.
echo Relancez START_BOT.bat pour utiliser
echo les nouveaux modeles!
echo.
pause
