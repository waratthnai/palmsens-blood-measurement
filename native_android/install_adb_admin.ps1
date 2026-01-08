# ADB Installer - Run as Administrator
# This script will elevate to admin automatically

# Check if running as administrator
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "Requesting Administrator privileges..." -ForegroundColor Yellow
    Write-Host "Please click 'Yes' on the UAC prompt" -ForegroundColor Cyan
    Write-Host ""
    
    # Restart script as administrator
    Start-Process powershell.exe -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`"" -Verb RunAs
    exit
}

# Now running as administrator
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  ADB (Android Debug Bridge) Installer" -ForegroundColor Cyan
Write-Host "  Running as Administrator" -ForegroundColor Green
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
        Write-Host ""
        Write-Host "Press Enter to exit..."
        Read-Host
        exit 0
    }
}

Write-Host "Step 1: Downloading Platform Tools..." -ForegroundColor Yellow

$url = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
$downloadPath = "$env:TEMP\platform-tools.zip"
$extractPath = "C:\platform-tools"

try {
    Write-Host "   URL: $url" -ForegroundColor Gray
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $url -OutFile $downloadPath -UseBasicParsing
    $ProgressPreference = 'Continue'
    
    $fileSize = [math]::Round((Get-Item $downloadPath).Length / 1MB, 2)
    Write-Host "   Download successful: $fileSize MB" -ForegroundColor Green
} catch {
    Write-Host "   Download failed: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Press Enter to exit..."
    Read-Host
    exit 1
}

Write-Host ""
Write-Host "Step 2: Installing..." -ForegroundColor Yellow

try {
    if (Test-Path $extractPath) {
        Write-Host "   Removing old folder..." -ForegroundColor Gray
        Remove-Item $extractPath -Recurse -Force
    }
    
    Write-Host "   Extracting files..." -ForegroundColor Gray
    Expand-Archive -Path $downloadPath -DestinationPath "C:\" -Force
    
    Write-Host "   Installed to: $extractPath" -ForegroundColor Green
} catch {
    Write-Host "   Installation failed: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Press Enter to exit..."
    Read-Host
    exit 1
}

Write-Host ""
Write-Host "Step 3: Adding to PATH..." -ForegroundColor Yellow

try {
    $currentPath = [Environment]::GetEnvironmentVariable("Path", "Machine")
    
    if ($currentPath -like "*$extractPath*") {
        Write-Host "   Already in PATH" -ForegroundColor Yellow
    } else {
        $newPath = $currentPath + ";" + $extractPath
        [Environment]::SetEnvironmentVariable("Path", $newPath, "Machine")
        Write-Host "   Added to PATH successfully!" -ForegroundColor Green
    }
    
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine")
    
} catch {
    Write-Host "   Failed to add to PATH: $_" -ForegroundColor Red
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

# Refresh PATH
$env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine")

$adbTest = Get-Command adb -ErrorAction SilentlyContinue

if ($adbTest) {
    $version = & adb version 2>&1 | Select-Object -First 3
    Write-Host "SUCCESS! ADB is working!" -ForegroundColor Green
    $version | ForEach-Object { Write-Host "   $_" -ForegroundColor Gray }
} else {
    Write-Host "ADB installed but not available in current session" -ForegroundColor Yellow
    Write-Host "Open NEW PowerShell and type: adb version" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. CLOSE this window and open NEW PowerShell" -ForegroundColor White
Write-Host ""
Write-Host "2. Enable USB Debugging on your phone:" -ForegroundColor White
Write-Host "   Settings -> About Phone -> Tap Build Number 7 times" -ForegroundColor Gray
Write-Host "   Settings -> Developer Options -> USB Debugging (ON)" -ForegroundColor Gray
Write-Host ""
Write-Host "3. Connect phone to PC via USB cable" -ForegroundColor White
Write-Host ""
Write-Host "4. Check if phone is detected:" -ForegroundColor White
Write-Host "   adb devices" -ForegroundColor Cyan
Write-Host ""
Write-Host "5. Build and install Android app:" -ForegroundColor White
Write-Host "   cd C:\Users\warat\Documents\project_t_oak\native_android" -ForegroundColor Cyan
Write-Host "   .\build_for_mobile.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Enter to exit..."
Read-Host
