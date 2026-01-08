# Setup Script for PalmSens Blood Measurement App
# สคริปต์สำหรับติดตั้งและเตรียมระบบ

Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "  Setup PalmSens Blood Measurement App" -ForegroundColor Yellow
Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host ""

# ฟังก์ชันตรวจสอบ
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

function Write-Step($step, $message) {
    Write-Host "`n[$step] " -ForegroundColor Green -NoNewline
    Write-Host $message -ForegroundColor White
}

function Write-Success($message) {
    Write-Host "  ✓ " -ForegroundColor Green -NoNewline
    Write-Host $message -ForegroundColor White
}

function Write-Error2($message) {
    Write-Host "  ✗ " -ForegroundColor Red -NoNewline
    Write-Host $message -ForegroundColor White
}

function Write-Warning2($message) {
    Write-Host "  ⚠ " -ForegroundColor Yellow -NoNewline
    Write-Host $message -ForegroundColor White
}

# ขั้นตอนที่ 1: ตรวจสอบ Python
Write-Step "1/6" "ตรวจสอบ Python"

if (Test-Command python) {
    $pythonVersion = python --version
    Write-Success "พบ Python: $pythonVersion"
    
    # ตรวจสอบเวอร์ชัน
    $version = python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
    $majorMinor = $version -split '\.'
    
    if ([int]$majorMinor[0] -ge 3 -and [int]$majorMinor[1] -ge 8) {
        Write-Success "Python version OK (>= 3.8)"
    } else {
        Write-Error2 "Python version ต่ำเกินไป (ต้องการ >= 3.8)"
        Write-Host "`nกรุณาติดตั้ง Python 3.8 ขึ้นไป จาก https://www.python.org/downloads/" -ForegroundColor Yellow
        exit 1
    }
} else {
    Write-Error2 "ไม่พบ Python"
    Write-Host "`nกรุณาติดตั้ง Python 3.8 ขึ้นไป จาก https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "อย่าลืมเช็ค 'Add Python to PATH' ระหว่างติดตั้ง" -ForegroundColor Yellow
    exit 1
}

# ขั้นตอนที่ 2: ตรวจสอบ pip
Write-Step "2/6" "ตรวจสอบ pip"

if (Test-Command pip) {
    $pipVersion = pip --version
    Write-Success "พบ pip: $pipVersion"
} else {
    Write-Error2 "ไม่พบ pip"
    Write-Host "`nกรุณาติดตั้ง pip" -ForegroundColor Yellow
    exit 1
}

# ขั้นตอนที่ 3: สร้าง Virtual Environment
Write-Step "3/6" "สร้าง Virtual Environment"

if (Test-Path "venv") {
    Write-Warning2 "Virtual environment มีอยู่แล้ว"
    $recreate = Read-Host "ต้องการสร้างใหม่? (y/N)"
    
    if ($recreate -eq "y" -or $recreate -eq "Y") {
        Write-Host "  กำลังลบ venv เก่า..." -ForegroundColor Cyan
        Remove-Item -Recurse -Force venv
        
        Write-Host "  กำลังสร้าง venv ใหม่..." -ForegroundColor Cyan
        python -m venv venv
        Write-Success "สร้าง Virtual environment สำเร็จ"
    }
} else {
    Write-Host "  กำลังสร้าง virtual environment..." -ForegroundColor Cyan
    python -m venv venv
    Write-Success "สร้าง Virtual environment สำเร็จ"
}

# ขั้นตอนที่ 4: เปิดใช้งาน Virtual Environment และติดตั้ง packages
Write-Step "4/6" "ติดตั้ง Python packages"

Write-Host "  กำลังเปิดใช้งาน virtual environment..." -ForegroundColor Cyan

# ตรวจสอบ execution policy
$policy = Get-ExecutionPolicy -Scope CurrentUser
if ($policy -eq "Restricted") {
    Write-Warning2 "Execution Policy เป็น Restricted"
    Write-Host "  กำลังเปลี่ยน Execution Policy..." -ForegroundColor Cyan
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
    Write-Success "เปลี่ยน Execution Policy สำเร็จ"
}

# เปิดใช้งาน venv และติดตั้ง
& .\venv\Scripts\Activate.ps1

Write-Host "  กำลังอัพเกรด pip..." -ForegroundColor Cyan
python -m pip install --upgrade pip --quiet

Write-Host "  กำลังติดตั้ง packages..." -ForegroundColor Cyan
pip install -r requirements.txt --quiet

if ($LASTEXITCODE -eq 0) {
    Write-Success "ติดตั้ง packages สำเร็จ"
} else {
    Write-Error2 "เกิดข้อผิดพลาดในการติดตั้ง packages"
    Write-Host "`nลองรันคำสั่งนี้ด้วยตนเอง:" -ForegroundColor Yellow
    Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
    Write-Host "  pip install -r requirements.txt" -ForegroundColor Cyan
}
    exit 1
}

# ขั้นตอนที่ 5: ตรวจสอบและคัดลอก PalmSens SDK
Write-Step "5/6" "ตรวจสอบและคัดลอก PalmSens SDK"

$sdkPath = "C:\PalmSens_SDK"
$sdkDllPath = "$sdkPath\python\src\pypalmsens\_libpalmsens\win"
$projectPath = Get-Location

if (Test-Path $sdkPath) {
    Write-Success "พบ PalmSens SDK ที่ $sdkPath"
    
    # สร้างโฟลเดอร์สำหรับ DLL
    $dllPath = Join-Path $projectPath "lib\palmsens"
    if (-not (Test-Path $dllPath)) {
        New-Item -ItemType Directory -Path $dllPath -Force | Out-Null
        Write-Success "สร้างโฟลเดอร์ lib\palmsens"
    }
    
    # คัดลอก DLL files
    if (Test-Path $sdkDllPath) {
        Write-Host "  📦 กำลังคัดลอก DLL files..." -ForegroundColor Yellow
        Copy-Item "$sdkDllPath\*.dll" -Destination $dllPath -Force
        
        $dllFiles = Get-ChildItem $dllPath -Filter "*.dll"
        Write-Success "คัดลอก $($dllFiles.Count) ไฟล์ DLL สำเร็จ"
        
        # แสดงไฟล์สำคัญ
        $importantDlls = @("PalmSens.Core.dll", "PalmSens.Core.Windows.BLE.dll")
        foreach ($dll in $importantDlls) {
            if (Test-Path (Join-Path $dllPath $dll)) {
                Write-Success "พบ $dll"
            } else {
                Write-Warning2 "ไม่พบ $dll"
            }
        }
    } else {
        Write-Error2 "ไม่พบโฟลเดอร์ DLL ที่ $sdkDllPath"
    }
} else {
    Write-Error2 "ไม่พบ PalmSens SDK ที่: $sdkPath"
    Write-Host "`nกรุณารันคำสั่ง:" -ForegroundColor Yellow
    Write-Host "  cd C:\ ; git clone https://github.com/PalmSens/PalmSens_SDK.git" -ForegroundColor Cyan
    Write-Host "หรือดาวน์โหลดจาก:" -ForegroundColor Yellow
    Write-Host "  https://github.com/PalmSens/PalmSens_SDK" -ForegroundColor Cyan
}
    Write-Host "`nและแตกไฟล์ไปที่ C:\PalmSens_SDK\" -ForegroundColor Yellow
    Write-Host "หรือแก้ไขไฟล์ src/palmsens_connector.py ให้ตรงกับ path ของคุณ" -ForegroundColor Yellow
}

# ขั้นตอนที่ 6: สร้างโฟลเดอร์ที่จำเป็น
Write-Step "6/6" "สร้างโฟลเดอร์"

$folders = @("data", "logs")

foreach ($folder in $folders) {
    if (Test-Path $folder) {
        Write-Success "โฟลเดอร์ $folder มีอยู่แล้ว"
    } else {
        New-Item -ItemType Directory -Path $folder | Out-Null
        Write-Success "สร้างโฟลเดอร์ $folder"
    }
}

# สรุปผล
Write-Host ""
Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "  ติดตั้งเสร็จสิ้น!" -ForegroundColor Green
Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host ""

Write-Host "ขั้นตอนต่อไป:" -ForegroundColor Yellow
Write-Host "  1. เชื่อมต่อเครื่อง PalmSens กับคอมพิวเตอร์" -ForegroundColor White
Write-Host "  2. ติดตั้ง driver (ถ้ายังไม่ได้ติดตั้ง)" -ForegroundColor White
Write-Host "  3. รันโปรแกรม:" -ForegroundColor White
Write-Host "     .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host "     python src/gui.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "หรือทดสอบการเชื่อมต่อ:" -ForegroundColor White
Write-Host "     python src/palmsens_connector.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "ดูคู่มือเพิ่มเติมที่: docs/MANUAL.md" -ForegroundColor Gray
Write-Host ""

# ปิด venv
deactivate
