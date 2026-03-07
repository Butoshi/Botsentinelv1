@echo off
title Sentinel Trading Bot
echo ========================================
echo    SENTINEL BOT - TRADING PUMPFUN
echo ========================================
echo.
echo Lancement du bot en mode SIMULATION...
echo.
cd /d "C:\Users\hicha\Desktop\Botsentinelv1-main"
echo Dossier: %CD%
echo.
python live_trading_bot.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERREUR: Le bot a rencontre un probleme.
    echo Code erreur: %ERRORLEVEL%
)
echo.
pause
