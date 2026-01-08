# Setup Script for PalmSens Blood Measurement App

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  Setup PalmSens Blood Measurement App" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

$projectPath = Get-Location

# Step 5: Copy PalmSens SDK DLLs
Write-Host "[5/6] Copy PalmSens SDK DLLs" -ForegroundColor Green

$sdkPath = "C:\PalmSens_SDK"
$sdkDllPath = "$sdkPath\python\src\pypalmsens\_libpalmsens\win"

if (Test-Path $sdkPath) {
    Write-Host "  Found PalmSens SDK" -ForegroundColor Green
    
    # Create lib folder
    $dllPath = Join-Path $projectPath "lib\palmsens"
    if (-not (Test-Path $dllPath)) {
        New-Item -ItemType Directory -Path $dllPath -Force | Out-Null
        Write-Host "  Created lib\palmsens folder" -ForegroundColor Green
    }
    
    # Copy DLL files
    if (Test-Path $sdkDllPath) {
        Write-Host "  Copying DLL files..." -ForegroundColor Yellow
        Copy-Item "$sdkDllPath\*.dll" -Destination $dllPath -Force
        
        $dllFiles = Get-ChildItem $dllPath -Filter "*.dll"
        Write-Host "  Copied $($dllFiles.Count) DLL files" -ForegroundColor Green
        
        # Show important files
        $importantDlls = @("PalmSens.Core.dll", "PalmSens.Core.Windows.BLE.dll")
        foreach ($dll in $importantDlls) {
            if (Test-Path (Join-Path $dllPath $dll)) {
                Write-Host "  Found $dll" -ForegroundColor Green
            } else {
                Write-Host "  Missing $dll" -ForegroundColor Yellow
            }
        }
    } else {
        Write-Host "  ERROR: DLL folder not found at $sdkDllPath" -ForegroundColor Red
    }
} else {
    Write-Host "  ERROR: SDK not found at $sdkPath" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please run:" -ForegroundColor Yellow
    Write-Host "  cd C:\ ; git clone https://github.com/PalmSens/PalmSens_SDK.git" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Done!" -ForegroundColor Green
