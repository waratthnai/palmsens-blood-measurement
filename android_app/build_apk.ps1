# Build APK Script for VS Code
# Simple way to build Android APK without Android Studio

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Building Android APK" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Change to android_app directory
Set-Location -Path $PSScriptRoot

# Check if gradlew exists
if (-not (Test-Path "gradlew.bat")) {
    Write-Host "[ERROR] gradlew.bat not found" -ForegroundColor Red
    Write-Host "[INFO] Please open this project in Android Studio once to generate gradlew" -ForegroundColor Yellow
    exit 1
}

Write-Host "[1/3] Cleaning previous builds..." -ForegroundColor Green
.\gradlew.bat clean

Write-Host ""
Write-Host "[2/3] Building Debug APK..." -ForegroundColor Green
.\gradlew.bat assembleDebug

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] Build failed!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "[3/3] Checking APK..." -ForegroundColor Green
$apkPath = "app\build\outputs\apk\debug\app-debug.apk"

if (Test-Path $apkPath) {
    $apkSize = (Get-Item $apkPath).Length / 1MB
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host " Build Successful!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "APK Location: $apkPath" -ForegroundColor White
    Write-Host "APK Size: $([math]::Round($apkSize, 2)) MB" -ForegroundColor White
    Write-Host ""
    Write-Host "Next Steps:" -ForegroundColor Yellow
    Write-Host "1. Drag & drop APK to emulator" -ForegroundColor White
    Write-Host "2. Or run: .\install_apk.ps1" -ForegroundColor White
    Write-Host ""
    
    # Open folder
    explorer.exe "app\build\outputs\apk\debug"
} else {
    Write-Host ""
    Write-Host "[ERROR] APK not found after build" -ForegroundColor Red
    exit 1
}
