@echo off
title Creation des Datasets
echo ========================================
echo    CREATION DES DATASETS POUR L'IA
echo ========================================
echo.
cd /d "%~dp0"

echo [1/2] Creation du dataset @ 10 secondes...
python create_dataset_10s.py
echo.

echo [2/2] Creation du dataset @ 15 secondes...
python create_dataset_15s.py
echo.

echo ========================================
echo    DATASETS CREES AVEC SUCCES!
echo ========================================
echo.
echo Fichiers crees:
echo   - dataset_10s_prediction.csv
echo   - dataset_15s_prediction.csv
echo.
echo Prochaine etape: Lancez ENTRAINER_MODELES.bat
echo.
pause
