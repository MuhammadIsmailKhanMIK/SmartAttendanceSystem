@echo off
echo ========================================
echo Face Recognition System - Server Start
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Please run: python setup.py
    pause
    exit /b 1
)

REM Check if port 5000 is in use
netstat -ano | findstr :5000 >nul
if %errorlevel% equ 0 (
    echo ⚠️  Port 5000 is already in use!
    echo.
    echo Attempting to stop existing processes...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr :5000') do (
        taskkill /PID %%a /F >nul 2>&1
    )
    timeout /t 2 >nul
    echo.
    echo If port is still in use, you can:
    echo   1. Run: stop_server.bat
    echo   2. Or use a different port: python run.py --port 5001
    echo.
)

:start_server
REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Change to backend directory
cd backend

REM Start the server
echo.
echo Starting server...
echo Open http://localhost:5000 in your browser
echo Press Ctrl+C to stop
echo.
python run.py

pause

