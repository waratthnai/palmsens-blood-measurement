# ดาวน์โหลดและติดตั้ง PalmSens SDK
# Version: 5.9 (WinForms SDK)

$sdkUrl = "https://assets.palmsens.com/app/uploads/2021/10/PalmSens-SDK-for-WinForms-5.9.zip"
$downloadPath = "$PSScriptRoot\PalmSens-SDK-5.9.zip"
$extractPath = "$PSScriptRoot\PalmSens-SDK-Temp"
$targetPath = "$PSScriptRoot\lib\palmsens"

Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "📥 PalmSens SDK Downloader & Installer" -ForegroundColor Cyan
Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host ""

# 1. ดาวน์โหลด SDK
Write-Host "1️⃣  กำลังดาวน์โหลด PalmSens SDK v5.9..." -ForegroundColor Yellow
Write-Host "   URL: $sdkUrl" -ForegroundColor Gray

try {
    # ใช้ TLS 1.2
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    
    # ดาวน์โหลด
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $sdkUrl -OutFile $downloadPath -UseBasicParsing
    $ProgressPreference = 'Continue'
    
    Write-Host "   ✅ ดาวน์โหลดสำเร็จ: $downloadPath" -ForegroundColor Green
    Write-Host "   ขนาดไฟล์: $([math]::Round((Get-Item $downloadPath).Length / 1MB, 2)) MB" -ForegroundColor Gray
} catch {
    Write-Host "   ❌ ดาวน์โหลดล้มเหลว: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# 2. แตกไฟล์ ZIP
Write-Host "2️⃣  กำลังแตกไฟล์ SDK..." -ForegroundColor Yellow

try {
    # ลบโฟลเดอร์เก่าถ้ามี
    if (Test-Path $extractPath) {
        Remove-Item $extractPath -Recurse -Force
    }
    
    # แตกไฟล์
    Expand-Archive -Path $downloadPath -DestinationPath $extractPath -Force
    Write-Host "   ✅ แตกไฟล์สำเร็จ" -ForegroundColor Green
} catch {
    Write-Host "   ❌ แตกไฟล์ล้มเหลว: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# 3. หาไฟล์ DLL ที่ต้องการ
Write-Host "3️⃣  กำลังค้นหาไฟล์ DLL..." -ForegroundColor Yellow

$dllFiles = Get-ChildItem -Path $extractPath -Filter "*.dll" -Recurse | 
    Where-Object { 
        $_.Name -like "PalmSens*" -or 
        $_.Name -eq "WinUSBNet.dll" -or
        $_.Name -like "System.*.dll" -or
        $_.Name -like "MathNet*.dll"
    }

Write-Host "   พบไฟล์ DLL: $($dllFiles.Count) ไฟล์" -ForegroundColor Gray

foreach ($dll in $dllFiles) {
    Write-Host "   • $($dll.Name)" -ForegroundColor Gray
}

Write-Host ""

# 4. คัดลอกไฟล์ไปยัง lib/palmsens
Write-Host "4️⃣  กำลังติดตั้ง DLL ไปยัง lib/palmsens..." -ForegroundColor Yellow

try {
    # สร้างโฟลเดอร์ถ้ายังไม่มี
    if (-not (Test-Path $targetPath)) {
        New-Item -Path $targetPath -ItemType Directory -Force | Out-Null
    }
    
    # สำรองไฟล์เก่า
    $backupPath = "$targetPath\backup_$(Get-Date -Format 'yyyyMMdd_HHmmss')"
    if (Test-Path "$targetPath\*.dll") {
        Write-Host "   📦 สำรองไฟล์เก่าไปยัง: $backupPath" -ForegroundColor Gray
        New-Item -Path $backupPath -ItemType Directory -Force | Out-Null
        Copy-Item "$targetPath\*.dll" -Destination $backupPath -Force
    }
    
    # คัดลอกไฟล์ใหม่
    $copiedCount = 0
    foreach ($dll in $dllFiles) {
        Copy-Item $dll.FullName -Destination $targetPath -Force
        $copiedCount++
    }
    
    Write-Host "   ✅ คัดลอกไฟล์สำเร็จ: $copiedCount ไฟล์" -ForegroundColor Green
} catch {
    Write-Host "   ❌ คัดลอกไฟล์ล้มเหลว: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# 5. ตรวจสอบไฟล์ที่ติดตั้ง
Write-Host "5️⃣  ตรวจสอบไฟล์ที่ติดตั้ง..." -ForegroundColor Yellow

$requiredDlls = @(
    "PalmSens.Core.dll",
    "PalmSens.Techniques.dll",
    "PalmSens.Devices.dll",
    "PalmSens.Comm.dll"
)

$allFound = $true
foreach ($dll in $requiredDlls) {
    $path = Join-Path $targetPath $dll
    if (Test-Path $path) {
        Write-Host "   ✅ $dll" -ForegroundColor Green
    } else {
        Write-Host "   ❌ $dll (ไม่พบ)" -ForegroundColor Red
        $allFound = $false
    }
}

Write-Host ""

# 6. ทำความสะอาด
Write-Host "6️⃣  ทำความสะอาดไฟล์ชั่วคราว..." -ForegroundColor Yellow

try {
    Remove-Item $downloadPath -Force
    Remove-Item $extractPath -Recurse -Force
    Write-Host "   ✅ ลบไฟล์ชั่วคราวแล้ว" -ForegroundColor Green
} catch {
    Write-Host "   ⚠️  ไม่สามารถลบไฟล์ชั่วคราว (ไม่เป็นปัญหา)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan

if ($allFound) {
    Write-Host "🎉 ติดตั้ง PalmSens SDK สำเร็จ!" -ForegroundColor Green
    Write-Host ""
    Write-Host "📂 ไฟล์ติดตั้งอยู่ที่: $targetPath" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "🚀 ขั้นตอนถัดไป:" -ForegroundColor Yellow
    Write-Host "   1. รัน: python test_connector_auto.py" -ForegroundColor White
    Write-Host "   2. หรือรัน Web App: cd web; python app.py" -ForegroundColor White
} else {
    Write-Host "⚠️  ติดตั้งไม่สมบูรณ์ - ขาดไฟล์บางไฟล์" -ForegroundColor Yellow
    Write-Host "   กรุณาตรวจสอบและดาวน์โหลด SDK เต็มรูปแบบจาก:" -ForegroundColor Gray
    Write-Host "   https://www.palmsens.com/knowledgebase-article/palmsens-sdks-for-net/" -ForegroundColor Cyan
}

Write-Host "=" -ForegroundColor Cyan -NoNewline
Write-Host ("=" * 59) -ForegroundColor Cyan
