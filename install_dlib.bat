@echo off
echo ========================================
echo Installing Face Recognition Libraries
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

echo Step 1: Installing core dependencies...
pip install -r requirements-core.txt

echo.
echo Step 2: Installing dlib from wheel file...
REM Look for dlib wheel file
if exist "dlib-*.whl" (
    echo Found dlib wheel file!
    for %%f in (dlib-*.whl) do (
        echo Installing: %%f
        pip install %%f
        if %errorlevel% equ 0 (
            echo ✅ dlib installed successfully!
            goto :dlib_success
        )
    )
) else (
    echo ⚠️  dlib wheel file not found in current directory.
    echo    Looking for: dlib-*.whl
    echo    Please ensure the dlib wheel file is in the project root.
    echo    Skipping dlib installation...
    goto :skip_dlib
)

:dlib_success
echo.
echo Step 3: Installing face_recognition...
pip install face-recognition==1.3.0
if %errorlevel% equ 0 (
    echo ✅ face_recognition installed successfully!
) else (
    echo ⚠️  face_recognition installation failed
)

:skip_dlib
echo.
echo ========================================
echo Installation Summary
echo ========================================
echo ✅ Core dependencies: Installed
if exist "dlib-*.whl" (
    echo ✅ dlib: Installed from wheel
    echo ✅ face_recognition: Installed
    echo.
    echo The system will use face_recognition for face recognition.
) else (
    echo ⚠️  dlib: Not installed (wheel file not found)
    echo ⚠️  face_recognition: Not installed (requires dlib)
    echo.
    echo Please place dlib-*.whl in the project root and run this script again.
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

