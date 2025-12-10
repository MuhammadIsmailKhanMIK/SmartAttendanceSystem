@echo off
echo ========================================
echo Stopping Face Recognition Server
echo ========================================
echo.

echo Finding processes using port 5000...
netstat -ano | findstr :5000

echo.
echo Attempting to stop processes on port 5000...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :5000') do (
    echo Stopping process ID: %%a
    taskkill /PID %%a /F 2>nul
    if %errorlevel% equ 0 (
        echo ✅ Process stopped successfully
    ) else (
        echo ⚠️  Could not stop process (may require admin rights)
    )
)

echo.
echo Done!
timeout /t 2 >nul

