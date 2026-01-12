@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo   MueSu Pilates LINE Bot System
echo   Starting All Services...
echo ========================================
echo.

cd /d "%~dp0"

echo [1/7] Checking environment...
echo Current directory: %CD%
echo.

echo [2/7] Checking required files...
set MISSING_FILES=0

if not exist "line_bot_server.py" (
    echo [ERROR] line_bot_server.py not found
    set MISSING_FILES=1
)

if not exist "MueSuPilatesBot.py" (
    echo [ERROR] MueSuPilatesBot.py not found
    set MISSING_FILES=1
)

if not exist "ngrok.exe" (
    echo [ERROR] ngrok.exe not found
    echo [INFO] Please download ngrok.exe from: https://ngrok.com/download
    echo [INFO] Place it in the same folder as Start.bat
    set MISSING_FILES=1
)

if not exist "line_bot_config.json" (
    echo [ERROR] line_bot_config.json not found
    set MISSING_FILES=1
)

if not exist "requirements.txt" (
    echo [ERROR] requirements.txt not found
    set MISSING_FILES=1
)

if %MISSING_FILES%==1 (
    echo.
    echo [ERROR] Missing required files. Cannot start service.
    echo Please check if all files are present.
    pause
    exit /b 1
)

echo [OK] All required files found
echo.

echo [3/7] Checking Python environment...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found in system PATH
    echo Please install Python 3.7 or higher
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo [OK] Python environment ready
echo.

echo [4/7] Stopping existing services...
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM ngrok.exe /T >nul 2>&1
echo [OK] Cleanup completed
echo.

echo [5/7] Waiting for port release...
timeout /t 2 /nobreak >nul

echo [6/7] Starting services...
echo   - LINE Bot Server
echo   - ngrok Tunnel
echo.

echo [IMPORTANT] Two windows will open:
echo   1. LINE Bot Server
echo   2. ngrok Tunnel
echo   Please DO NOT close them!
echo.

echo Starting in 3 seconds...
timeout /t 3 /nobreak >nul

echo.
echo Starting LINE Bot Server...
start "MueSu LINE Bot Server" /D "%~dp0" cmd /k "chcp 65001 >nul 2>&1 && python line_bot_server.py"

echo Waiting for server to start...
timeout /t 5 /nobreak >nul

echo [OK] LINE Bot Server started
echo.

echo Starting ngrok tunnel...
start "ngrok Tunnel" /D "%~dp0" cmd /k "chcp 65001 >nul 2>&1 && echo ngrok Tunnel && echo ================= && echo Please copy the HTTPS Forwarding URL below && echo Webhook URL format: https://xxxxxx.ngrok-free.app/callback && echo. && ngrok.exe http 5000"

echo.
echo Waiting for ngrok to start...
timeout /t 5 /nobreak >nul

echo Getting ngrok URL...
timeout /t 2 /nobreak >nul

:GET_NGROK_URL
powershell -Command "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; try { $response = Invoke-WebRequest -Uri 'http://localhost:4040/api/tunnels' -UseBasicParsing; $tunnels = ($response.Content | ConvertFrom-Json).tunnels; $httpsUrl = ($tunnels | Where-Object { $_.proto -eq 'https' }).public_url; if ($httpsUrl) { Write-Host ''; Write-Host '========================================'; Write-Host 'ngrok URL retrieved successfully!'; Write-Host '========================================'; Write-Host 'Webhook URL:'; Write-Host ($httpsUrl + '/callback') -ForegroundColor Green; Write-Host ''; Write-Host 'Please copy the green URL above to LINE Developers Console' -ForegroundColor Cyan; Write-Host '========================================'; } else { Write-Host 'Waiting for ngrok URL...'; } } catch { Write-Host 'Cannot connect to ngrok API. Please check if ngrok is running.'; }"

if errorlevel 1 (
    echo Retrying to get ngrok URL...
    timeout /t 3 /nobreak >nul
    goto GET_NGROK_URL
)

echo.
echo [7/7] All services started successfully!
echo.
echo ========================================
echo Next Steps:
echo ========================================
echo.
echo 1. Copy the Webhook URL shown above
echo.
echo 2. Update LINE Developers Console
echo    - Go to: https://developers.line.biz/console/
echo    - Select your Channel (ID: 2008852444)
echo    - Paste the Webhook URL
echo    - Click Update and enable "Use webhook"
echo    - Click Verify to test (should show Success)
echo.
echo 3. Test LINE Bot
echo    - Scan QR Code to add Bot as friend
echo    - Send "#1" or "available" to test
echo.
echo To stop services, run: StopAll.bat
echo.

echo Open ngrok Web Interface? (y/n)
set /p choice="Enter your choice: "
if /i "%choice%"=="y" (
    start http://127.0.0.1:4040
    echo [OK] ngrok Web Interface opened
)

echo.
echo System started! Enjoy!
pause
