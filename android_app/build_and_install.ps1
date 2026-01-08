# Complete Workflow: Build + Install APK
# One-click solution

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Build & Install Android App" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Build APK
Write-Host "Step 1: Building APK..." -ForegroundColor Yellow
Write-Host ""
& "$PSScriptRoot\build_apk.ps1"

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] Build failed" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 2: Installing to Emulator..." -ForegroundColor Yellow
Write-Host ""
& "$PSScriptRoot\install_apk.ps1"

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host " All Done!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
}
