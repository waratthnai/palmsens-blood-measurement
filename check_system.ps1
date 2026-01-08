# System Check Script
# สคริปต์ตรวจสอบความพร้อมของระบบ

Write-Host ""
Write-Host "🔍 ตรวจสอบความพร้อมของระบบ" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Gray
Write-Host ""

# ฟังก์ชันช่วยเหลือ
function Test-Command($command) {
    try {
        if (Get-Command $command -ErrorAction Stop) {
            return $true
        }
    }
    catch {
        return $false
    }
}

function Write-Check($item, $status, $detail = "") {
    $icon = if ($status -eq "OK") { "✓" } elseif ($status -eq "WARN") { "⚠" } else { "✗" }
    $color = if ($status -eq "OK") { "Green" } elseif ($status -eq "WARN") { "Yellow" } else { "Red" }
    
    Write-Host "  $icon " -ForegroundColor $color -NoNewline
    Write-Host "$item" -NoNewline
    
    if ($detail) {
        Write-Host " - $detail" -ForegroundColor Gray
    } else {
        Write-Host ""
    }
}

# 1. ตรวจสอบ Python
Write-Host "1. Python" -ForegroundColor Yellow
if (Test-Command python) {
    $version = python --version
    Write-Check "Python" "OK" $version
    
    # ตรวจสอบเวอร์ชัน
    $ver = python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
    $parts = $ver -split '\.'
    if ([int]$parts[0] -ge 3 -and [int]$parts[1] -ge 8) {
        Write-Check "Python Version" "OK" ">= 3.8"
    } else {
        Write-Check "Python Version" "FAIL" "ต้องการ >= 3.8"
    }
} else {
    Write-Check "Python" "FAIL" "ไม่พบ Python"
}

# 2. ตรวจสอบ pip
Write-Host "`n2. pip" -ForegroundColor Yellow
if (Test-Command pip) {
    $pipVer = pip --version
    Write-Check "pip" "OK" $pipVer
} else {
    Write-Check "pip" "FAIL" "ไม่พบ pip"
}

# 3. ตรวจสอบ Virtual Environment
Write-Host "`n3. Virtual Environment" -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Check "venv folder" "OK" "พบโฟลเดอร์ venv"
    
    if (Test-Path "venv\Scripts\python.exe") {
        Write-Check "venv Python" "OK"
    } else {
        Write-Check "venv Python" "FAIL" "venv อาจเสียหาย"
    }
} else {
    Write-Check "venv" "WARN" "ยังไม่ได้สร้าง virtual environment"
}

# 4. ตรวจสอบ Python Packages
Write-Host "`n4. Python Packages" -ForegroundColor Yellow

# เปิด venv ถ้ามี
if (Test-Path "venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
}

$packages = @(
    "pythonnet",
    "numpy",
    "pandas",
    "matplotlib",
    "openpyxl"
)

foreach ($pkg in $packages) {
    $installed = pip show $pkg 2>$null
    if ($installed) {
        $version = ($installed | Select-String "Version:").ToString().Split(":")[1].Trim()
        Write-Check $pkg "OK" "v$version"
    } else {
        Write-Check $pkg "FAIL" "ยังไม่ได้ติดตั้ง"
    }
}

# 5. ตรวจสอบ .NET Framework
Write-Host "`n5. .NET Framework" -ForegroundColor Yellow
$netVersions = Get-ChildItem 'HKLM:\SOFTWARE\Microsoft\NET Framework Setup\NDP' -Recurse | 
    Get-ItemProperty -Name Version, Release -ErrorAction SilentlyContinue |
    Where-Object { $_.Version -match '^4\.' } |
    Select-Object -First 1

if ($netVersions) {
    Write-Check ".NET Framework" "OK" "Version $($netVersions.Version)"
} else {
    Write-Check ".NET Framework" "WARN" "ไม่พบหรือต่ำกว่า 4.0"
}

# 6. ตรวจสอบ PalmSens SDK
Write-Host "`n6. PalmSens SDK" -ForegroundColor Yellow

$sdkPath = "C:\PalmSens_SDK\SDK .NET Standard\SDK"

if (Test-Path $sdkPath) {
    Write-Check "SDK Path" "OK" $sdkPath
    
    $dlls = @(
        "PalmSens.Core.dll",
        "PalmSens.Devices.dll",
        "PalmSens.Techniques.dll"
    )
    
    foreach ($dll in $dlls) {
        if (Test-Path (Join-Path $sdkPath $dll)) {
            Write-Check $dll "OK"
        } else {
            Write-Check $dll "FAIL" "ไม่พบไฟล์"
        }
    }
} else {
    Write-Check "SDK Path" "FAIL" "ไม่พบที่: $sdkPath"
}

# 7. ตรวจสอบโฟลเดอร์โปรเจค
Write-Host "`n7. โครงสร้างโปรเจค" -ForegroundColor Yellow

$folders = @("src", "data", "docs", "tests")
foreach ($folder in $folders) {
    if (Test-Path $folder) {
        Write-Check "Folder: $folder" "OK"
    } else {
        Write-Check "Folder: $folder" "WARN" "ไม่พบโฟลเดอร์"
    }
}

$files = @(
    "src\palmsens_connector.py",
    "src\measurement.py",
    "src\data_processor.py",
    "src\gui.py",
    "requirements.txt",
    "README.md"
)

foreach ($file in $files) {
    if (Test-Path $file) {
        Write-Check "File: $(Split-Path $file -Leaf)" "OK"
    } else {
        Write-Check "File: $(Split-Path $file -Leaf)" "FAIL" "ไม่พบไฟล์"
    }
}

# 8. ตรวจสอบ COM Ports (สำหรับ PalmSens)
Write-Host "`n8. COM Ports" -ForegroundColor Yellow

try {
    $ports = [System.IO.Ports.SerialPort]::GetPortNames()
    if ($ports.Count -gt 0) {
        Write-Check "COM Ports" "OK" "พบ $($ports.Count) port(s)"
        foreach ($port in $ports) {
            Write-Host "     - $port" -ForegroundColor Gray
        }
    } else {
        Write-Check "COM Ports" "WARN" "ไม่พบ COM port"
    }
} catch {
    Write-Check "COM Ports" "WARN" "ไม่สามารถตรวจสอบได้"
}

# สรุป
Write-Host ""
Write-Host "=" * 60 -ForegroundColor Gray
Write-Host "สรุปผลการตรวจสอบ" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Gray
Write-Host ""

$allGood = $true

# ตรวจสอบข้อกำหนดที่จำเป็น
if (-not (Test-Command python)) {
    Write-Host "❌ กรุณาติดตั้ง Python 3.8+" -ForegroundColor Red
    $allGood = $false
}

if (-not (Test-Path $sdkPath)) {
    Write-Host "❌ กรุณาดาวน์โหลด PalmSens SDK" -ForegroundColor Red
    $allGood = $false
}

if (-not (Test-Path "venv")) {
    Write-Host "⚠️  กรุณารัน setup.ps1 เพื่อสร้าง virtual environment" -ForegroundColor Yellow
    $allGood = $false
}

if ($allGood) {
    Write-Host "✅ ระบบพร้อมใช้งาน!" -ForegroundColor Green
    Write-Host ""
    Write-Host "รันโปรแกรม:" -ForegroundColor Cyan
    Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
    Write-Host "  python src\gui.py" -ForegroundColor White
} else {
    Write-Host "⚠️  กรุณาแก้ไขปัญหาตามที่แสดงด้านบน" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "ดูคู่มือที่:" -ForegroundColor Cyan
    Write-Host "  docs\QUICKSTART.md" -ForegroundColor White
    Write-Host "  docs\MANUAL.md" -ForegroundColor White
}

Write-Host ""

# ปิด venv
deactivate
