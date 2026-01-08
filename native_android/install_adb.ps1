# ADB (Android Debug Bridge) Auto Installer
# Lightweight Platform Tools installer

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  ADB (Android Debug Bridge) Installer" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check if ADB already exists
$adbExists = Get-Command adb -ErrorAction SilentlyContinue

if ($adbExists) {
    Write-Host "ADB already installed!" -ForegroundColor Green
    $version = adb version 2>&1 | Select-String "Android Debug Bridge version"
    Write-Host "   $version" -ForegroundColor Gray
    Write-Host ""
    
    $continue = Read-Host "Install new version? (y/n)"
    if ($continue -ne 'y') {
        Write-Host "Cancelled" -ForegroundColor Yellow
        exit 0
    }
}

Write-Host "Step 1: Downloading Platform Tools..." -ForegroundColor Yellow

# URL ของ Platform Tools (ปรับตาม platform ของ Windows)
$url = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
$downloadPath = "$env:TEMP\platform-tools.zip"
$extractPath = "C:\platform-tools"

try {
    # Download
    Write-Host "   URL: $url" -ForegroundColor Gray
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $url -OutFile $downloadPath -UseBasicParsing
    $ProgressPreference = 'Continue'
    
    $fileSize = [math]::Round((Get-Item $downloadPath).Length / 1MB, 2)
    Write-Host "   Download successful: $fileSize MB" -ForegroundColor Green
} catch {
    Write-Host "   Download failed: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 2: Installing..." -ForegroundColor Yellow

try {
    # Remove old folder if exists
    if (Test-Path $extractPath) {
        Write-Host "   Removing old folder..." -ForegroundColor Gray
        Remove-Item $extractPath -Recurse -Force
    }
    
    # Extract files
    Write-Host "   Extracting files..." -ForegroundColor Gray
    Expand-Archive -Path $downloadPath -DestinationPath "C:\" -Force
    
    Write-Host "   Installed to: $extractPath" -ForegroundColor Green
} catch {
    Write-Host "   Installation failed: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 3: Adding to PATH..." -ForegroundColor Yellow

try {
    # Check if already in PATH
    $currentPath = [Environment]::GetEnvironmentVariable("Path", "Machine")
    
    if ($currentPath -like "*$extractPath*") {
        Write-Host "   Already in PATH" -ForegroundColor Yellow
    } else {
        # Add to PATH
        $newPath = $currentPath + ";" + $extractPath
        [Environment]::SetEnvironmentVariable("Path", $newPath, "Machine")
        
        Write-Host "   Added to PATH" -ForegroundColor Green
    }
    
    # Update PATH in current session
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine")
    
} catch {
    Write-Host "   Failed to add to PATH: $_" -ForegroundColor Red
    Write-Host "   Please add manually:" -ForegroundColor Yellow
    Write-Host "   1. Win+R -> sysdm.cpl -> Enter" -ForegroundColor Gray
    Write-Host "   2. Advanced -> Environment Variables" -ForegroundColor Gray
    Write-Host "   3. System variables -> Path -> Edit" -ForegroundColor Gray
    Write-Host "   4. New -> Add: $extractPath" -ForegroundColor Gray
}

Write-Host ""
Write-Host "Step 4: Cleaning up..." -ForegroundColor Yellow

try {
    Remove-Item $downloadPath -Force
    Write-Host "   Temporary files removed" -ForegroundColor Green
} catch {
    Write-Host "   Could not remove temporary files" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  ADB Installation Complete!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Test ADB
Write-Host "Testing ADB..." -ForegroundColor Yellow
Write-Host ""

# Refresh PATH
$env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine")

$adbTest = Get-Command adb -ErrorAction SilentlyContinue

if ($adbTest) {
    $version = & adb version 2>&1 | Select-Object -First 3
    Write-Host "ADB is working!" -ForegroundColor Green
    $version | ForEach-Object { Write-Host "   $_" -ForegroundColor Gray }
    Write-Host ""
} else {
    Write-Host "ADB not available in current session" -ForegroundColor Yellow
    Write-Host "   Please:" -ForegroundColor Cyan
    Write-Host "   1. Close this PowerShell" -ForegroundColor White
    Write-Host "   2. Open new PowerShell" -ForegroundColor White
    Write-Host "   3. Type: adb version" -ForegroundColor White
    Write-Host ""
}

Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Enable USB Debugging on your phone:" -ForegroundColor White
Write-Host "   Settings -> About Phone -> Tap Build Number 7 times" -ForegroundColor Gray
Write-Host "   Settings -> Developer Options -> USB Debugging (ON)" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Connect phone to PC via USB" -ForegroundColor White
Write-Host ""
Write-Host "3. Check connection:" -ForegroundColor White
Write-Host "   adb devices" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. Build and install app:" -ForegroundColor White
Write-Host "   cd native_android" -ForegroundColor Cyan
Write-Host "   .\build_for_mobile.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "For more info: INSTALL_ADB.md" -ForegroundColor Gray
Write-Host "============================================================" -ForegroundColor Cyan
