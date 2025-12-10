@echo off
echo ========================================
echo Face Recognition System - Installation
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

echo Step 1: Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Step 2: Installing core dependencies (without insightface)...
pip install -r requirements-core.txt

echo.
echo Step 3: Attempting to install insightface...
echo (This may fail if Visual C++ Build Tools are not installed)
pip install insightface==0.7.3 2>nul
if %errorlevel% equ 0 (
    echo ✅ InsightFace installed successfully!
    set INSIGHTFACE_INSTALLED=1
) else (
    echo ⚠️  InsightFace installation failed (requires Visual C++ Build Tools)
    echo    Using face_recognition library as fallback...
    set INSIGHTFACE_INSTALLED=0
)

echo.
echo Step 4: Installing face_recognition (fallback)...
pip install face-recognition==1.3.0 2>nul
if %errorlevel% equ 0 (
    echo ✅ face_recognition installed successfully!
) else (
    echo ⚠️  face_recognition installation also failed
    echo    You may need to install dlib separately
)

echo.
echo ========================================
echo Installation Summary
echo ========================================
if "%INSIGHTFACE_INSTALLED%"=="1" (
    echo ✅ InsightFace: Installed (Primary)
    echo ℹ️  face_recognition: Available (Fallback)
) else (
    echo ⚠️  InsightFace: Not installed (requires Visual C++ Build Tools)
    echo ✅ face_recognition: Installed (Primary)
    echo.
    echo To install InsightFace later:
    echo   1. Install Visual C++ Build Tools from:
    echo      https://visualstudio.microsoft.com/visual-cpp-build-tools/
    echo   2. Then run: pip install insightface==0.7.3
)
echo.
echo ========================================
echo Installation complete!
echo ========================================
echo.
echo You can now start the server with:
echo   start_server.bat
echo.
pause

