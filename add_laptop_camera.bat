@echo off
echo ========================================
echo Adding Default Laptop Camera
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Please run: python setup.py
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Change to backend directory
cd backend

REM Run the script
python add_default_camera.py

echo.
pause

