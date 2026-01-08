# Android Emulator Launcher Script
# Usage: .\run_emulator.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Android Emulator Launcher" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Find Android SDK
$androidHome = $env:ANDROID_HOME
if (-not $androidHome) {
    $androidHome = "$env:LOCALAPPDATA\Android\Sdk"
}

$emulatorPath = "$androidHome\emulator\emulator.exe"
$adbPath = "$androidHome\platform-tools\adb.exe"

if (-not (Test-Path $emulatorPath)) {
    Write-Host "[ERROR] Android Emulator not found" -ForegroundColor Red
    Write-Host "Please install Android Studio and create an AVD" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Read guide: RUN_ON_EMULATOR.md" -ForegroundColor Cyan
    exit 1
}

# List available AVDs
Write-Host "[INFO] Available Android Virtual Devices:" -ForegroundColor Green
& $emulatorPath -list-avds
Write-Host ""

# Get AVDs
$avds = & $emulatorPath -list-avds
if ($avds.Count -eq 0) {
    Write-Host "[ERROR] No AVD found" -ForegroundColor Red
    Write-Host "Please create an AVD in Android Studio first" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Read guide: RUN_ON_EMULATOR.md" -ForegroundColor Cyan
    exit 1
}

$avdName = $avds[0]
Write-Host "[INFO] Using AVD: $avdName" -ForegroundColor Cyan
Write-Host ""

# Check if emulator is already running
$runningDevices = & $adbPath devices | Select-String "emulator"
if ($runningDevices) {
    Write-Host "[OK] Emulator is already running" -ForegroundColor Green
} else {
    Write-Host "[INFO] Starting emulator..." -ForegroundColor Yellow
    Write-Host "[WAIT] This will take 30-60 seconds..." -ForegroundColor Yellow
    
    # Start emulator in background
    Start-Process -FilePath $emulatorPath -ArgumentList "-avd", $avdName -WindowStyle Minimized
    
    # Wait for boot
    Write-Host "[WAIT] Waiting for emulator to boot..."
    Start-Sleep -Seconds 10
    
    $timeout = 60
    $elapsed = 0
    while ($elapsed -lt $timeout) {
        $devices = & $adbPath devices | Select-String "device$"
        if ($devices) {
            Write-Host ""
            Write-Host "[OK] Emulator is ready!" -ForegroundColor Green
            break
        }
        Start-Sleep -Seconds 2
        $elapsed += 2
        Write-Host "." -NoNewline
    }
    
    if ($elapsed -ge $timeout) {
        Write-Host ""
        Write-Host "[WARN] Emulator is taking longer than expected" -ForegroundColor Yellow
        Write-Host "       Please wait a bit more..." -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Next Steps:" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Open Android Studio" -ForegroundColor White
Write-Host "2. Open project: android_app" -ForegroundColor White
Write-Host "3. Click Run button or press Shift + F10" -ForegroundColor White
Write-Host "4. Select the running emulator" -ForegroundColor White
Write-Host "5. Wait for install and launch" -ForegroundColor White
Write-Host ""
Write-Host "[IMPORTANT] Run Flask Server first:" -ForegroundColor Yellow
Write-Host "            cd web ; python app.py" -ForegroundColor Gray
Write-Host ""
