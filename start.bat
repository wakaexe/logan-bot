@echo off
echo Discord Bot + Web Panel Launcher
echo =================================
echo.
echo 1. Start Bot Only
echo 2. Start Web Panel Only
echo 3. Start Both (separate windows)
echo 4. Initialize Database
echo.
set /p choice="Enter choice (1-4): "

if "%choice%"=="1" (
    echo Starting Bot...
    python bot/main.py
)

if "%choice%"=="2" (
    echo Starting Web Panel...
    python -m web.app
)

if "%choice%"=="3" (
    echo Starting Bot in new window...
    start python bot/main.py
    echo Starting Web Panel in new window...
    start python -m web.app
    echo Both services started!
)

if "%choice%"=="4" (
    echo Initializing Database...
    python -c "from shared.database import init_db; init_db()"
    echo Database initialized!
)

pause
