@echo off
echo ========================================
echo  Installing APK to Emulator
echo ========================================
echo.

cd /d "%~dp0"

echo [INFO] Building Debug APK...
call gradlew.bat assembleDebug

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

echo.
echo [INFO] Installing to device...
call gradlew.bat installDebug

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Install failed!
    pause
    exit /b 1
)

echo.
echo [OK] Installation successful!
echo [INFO] Launching app...

adb shell am start -n com.palmsens.bloodmeasurement/.MainActivity

echo.
echo [OK] App launched!
pause
