# Build and Install Native Android App
# For direct use with mobile phone

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  PalmSens Native Android App - Build & Install" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

$projectPath = "$PSScriptRoot"

# Check if in native_android folder
if (-not (Test-Path "$projectPath\app\build.gradle.kts")) {
    Write-Host "Android project not found!" -ForegroundColor Red
    Write-Host "   Please run this script in native_android folder" -ForegroundColor Yellow
    exit 1
}

Write-Host "Step 1: Checking Android devices..." -ForegroundColor Yellow
Write-Host ""

# Check ADB
$adbPath = Get-Command adb -ErrorAction SilentlyContinue
if (-not $adbPath) {
    Write-Host "ADB (Android Debug Bridge) not found!" -ForegroundColor Red
    Write-Host "   Please install Android SDK Platform Tools" -ForegroundColor Yellow
    Write-Host "   https://developer.android.com/studio/releases/platform-tools" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Or install Android Studio: https://developer.android.com/studio" -ForegroundColor Cyan
    exit 1
}

# Check connected devices
$devices = adb devices | Select-String -Pattern "device$"

if ($devices.Count -eq 0) {
    Write-Host "No Android device found" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please:" -ForegroundColor Cyan
    Write-Host "  1. Connect phone to PC via USB" -ForegroundColor White
    Write-Host "  2. Enable USB Debugging on phone" -ForegroundColor White
    Write-Host "  3. Allow USB Debugging on phone" -ForegroundColor White
    Write-Host ""
    Write-Host "How to enable USB Debugging:" -ForegroundColor Yellow
    Write-Host "  Settings -> About Phone -> Tap Build Number 7 times" -ForegroundColor Gray
    Write-Host "  Settings -> Developer Options -> USB Debugging (ON)" -ForegroundColor Gray
    Write-Host ""
    
    $continue = Read-Host "Build APK for later installation? (y/n)"
    if ($continue -ne 'y') {
        exit 1
    }
    $deviceConnected = $false
} else {
    Write-Host "Android device(s) found:" -ForegroundColor Green
    adb devices | Select-String -Pattern "device$" | ForEach-Object {
        Write-Host "   $($_.Line)" -ForegroundColor Gray
    }
    $deviceConnected = $true
}

Write-Host ""
Write-Host "Step 2: Building APK..." -ForegroundColor Yellow
Write-Host "   (This may take 2-5 minutes)" -ForegroundColor Gray
Write-Host ""

# Build APK
try {
    & "$projectPath\gradlew.bat" assembleDebug
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host ""
        Write-Host "Build failed!" -ForegroundColor Red
        exit 1
    }
} catch {
    Write-Host ""
    Write-Host "Build error: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Build successful!" -ForegroundColor Green

# Find APK
$apkPath = "$projectPath\app\build\outputs\apk\debug\app-debug.apk"

if (-not (Test-Path $apkPath)) {
    Write-Host "APK file not found: $apkPath" -ForegroundColor Red
    exit 1
}

$apkSize = [math]::Round((Get-Item $apkPath).Length / 1MB, 2)
Write-Host "   File: $apkPath" -ForegroundColor Gray
Write-Host "   Size: $apkSize MB" -ForegroundColor Gray

Write-Host ""

if ($deviceConnected) {
    Write-Host "Step 3: Installing APK on phone..." -ForegroundColor Yellow
    Write-Host ""
    
    try {
        adb install -r $apkPath
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "Installation successful!" -ForegroundColor Green
            Write-Host ""
            Write-Host "============================================================" -ForegroundColor Cyan
            Write-Host "  Complete!" -ForegroundColor Green
            Write-Host "============================================================" -ForegroundColor Cyan
            Write-Host ""
            Write-Host "Next Steps:" -ForegroundColor Yellow
            Write-Host ""
            Write-Host "1. Connect USB OTG Adapter to phone" -ForegroundColor White
            Write-Host "2. Connect PalmSens to USB OTG Adapter" -ForegroundColor White
            Write-Host "3. Open 'PalmSens Blood Measurement' app" -ForegroundColor White
            Write-Host "4. Allow USB Permission" -ForegroundColor White
            Write-Host "5. Tap 'Scan Devices'" -ForegroundColor White
            Write-Host "6. Select device to connect" -ForegroundColor White
            Write-Host ""
            Write-Host "For more info: MOBILE_USAGE_GUIDE.md" -ForegroundColor Cyan
            Write-Host "============================================================" -ForegroundColor Cyan
        } else {
            Write-Host ""
            Write-Host "Installation failed!" -ForegroundColor Red
            Write-Host "   Try disconnect and reconnect USB cable" -ForegroundColor Yellow
        }
    } catch {
        Write-Host ""
        Write-Host "Installation error: $_" -ForegroundColor Red
    }
} else {
    Write-Host "Step 3: APK ready!" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "File location: $apkPath" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "How to install:" -ForegroundColor Yellow
    Write-Host "  1. Copy APK file to phone" -ForegroundColor White
    Write-Host "  2. Open APK file on phone" -ForegroundColor White
    Write-Host "  3. Allow install from unknown sources" -ForegroundColor White
    Write-Host "  4. Tap Install" -ForegroundColor White
}

Write-Host ""
