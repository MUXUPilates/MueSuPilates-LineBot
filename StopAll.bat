@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo   MueSu Pilates LINE Bot
echo   Stopping All Services...
echo ========================================
echo.

echo Stopping Python processes...
taskkill /F /IM python.exe /T >nul 2>&1
if errorlevel 1 (
    echo [INFO] No Python process running
) else (
    echo [OK] Python processes stopped
)

echo.
echo Stopping ngrok processes...
taskkill /F /IM ngrok.exe /T >nul 2>&1
if errorlevel 1 (
    echo [INFO] No ngrok process running
) else (
    echo [OK] ngrok processes stopped
)

echo.
echo Waiting for port release...
timeout /t 2 /nobreak >nul

echo.
echo [OK] All services stopped
echo.
pause
