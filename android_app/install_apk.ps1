# Install APK to Emulator
# Simple script to install APK to running emulator

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Installing APK to Emulator" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Find adb
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"

if (-not (Test-Path $adb)) {
    Write-Host "[ERROR] adb not found" -ForegroundColor Red
    Write-Host "[INFO] Please install Android SDK" -ForegroundColor Yellow
    exit 1
}

# Check for APK
$apkPath = "app\build\outputs\apk\debug\app-debug.apk"

if (-not (Test-Path $apkPath)) {
    Write-Host "[ERROR] APK not found" -ForegroundColor Red
    Write-Host "[INFO] Run .\build_apk.ps1 first" -ForegroundColor Yellow
    exit 1
}

# Check devices
Write-Host "[INFO] Checking devices..." -ForegroundColor Cyan
$devices = & $adb devices | Select-String "device$"

if (-not $devices) {
    Write-Host "[ERROR] No emulator/device connected" -ForegroundColor Red
    Write-Host "[INFO] Start emulator first: .\run_emulator.ps1" -ForegroundColor Yellow
    exit 1
}

Write-Host "[OK] Device found" -ForegroundColor Green
Write-Host ""

# Install APK
Write-Host "[INFO] Installing APK..." -ForegroundColor Cyan
& $adb install -r $apkPath

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host " Installation Successful!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "App installed on emulator" -ForegroundColor White
    Write-Host ""
    Write-Host "Open app:" -ForegroundColor Yellow
    Write-Host "1. Open App Drawer on emulator (swipe up)" -ForegroundColor White
    Write-Host "2. Find 'PalmSens Blood Measurement'" -ForegroundColor White
    Write-Host "3. Tap to open" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host ""
    Write-Host "[ERROR] Installation failed" -ForegroundColor Red
    exit 1
}
