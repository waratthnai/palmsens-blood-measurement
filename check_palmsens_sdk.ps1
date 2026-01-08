# ตรวจสอบ PalmSens SDK Installation

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  PalmSens SDK Installation Checker" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

$sdkPath = "$PSScriptRoot\lib\palmsens"

# ตรวจสอบว่าโฟลเดอร์มีหรือไม่
if (-not (Test-Path $sdkPath)) {
    Write-Host "โฟลเดอร์ lib\palmsens ไม่มี" -ForegroundColor Red
    Write-Host "กำลังสร้างโฟลเดอร์..." -ForegroundColor Yellow
    New-Item -Path $sdkPath -ItemType Directory -Force | Out-Null
    Write-Host "สร้างโฟลเดอร์เรียบร้อย" -ForegroundColor Green
}

Write-Host "ตำแหน่ง SDK: $sdkPath" -ForegroundColor Gray
Write-Host ""

# รายการไฟล์ที่ต้องการ
$requiredDlls = @(
    @{Name="PalmSens.Core.dll"; Critical=$true},
    @{Name="PalmSens.Techniques.dll"; Critical=$true},
    @{Name="PalmSens.Devices.dll"; Critical=$true},
    @{Name="PalmSens.Comm.dll"; Critical=$true},
    @{Name="PalmSens.DataFiles.dll"; Critical=$false},
    @{Name="PalmSens.Core.Windows.dll"; Critical=$false},
    @{Name="WinUSBNet.dll"; Critical=$false}
)

Write-Host "ตรวจสอบไฟล์ DLL:" -ForegroundColor Yellow
Write-Host ""

$allCriticalFound = $true
$foundCount = 0

foreach ($dll in $requiredDlls) {
    $path = Join-Path $sdkPath $dll.Name
    $exists = Test-Path $path
    
    if ($exists) {
        $fileInfo = Get-Item $path
        $sizeKB = [math]::Round($fileInfo.Length / 1KB, 1)
        
        if ($dll.Critical) {
            Write-Host "  ✅ $($dll.Name) ($sizeKB KB)" -ForegroundColor Green
        } else {
            Write-Host "  ✅ $($dll.Name) ($sizeKB KB)" -ForegroundColor Gray
        }
        $foundCount++
    } else {
        if ($dll.Critical) {
            Write-Host "  ❌ $($dll.Name) - ไม่พบ!" -ForegroundColor Red
            $allCriticalFound = $false
        } else {
            Write-Host "  ⚠️  $($dll.Name) - ไม่พบ (ไม่จำเป็น)" -ForegroundColor Yellow
        }
    }
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan

if ($allCriticalFound) {
    Write-Host "สถานะ: SDK ติดตั้งครบถ้วน!" -ForegroundColor Green
    Write-Host ""
    Write-Host "ไฟล์ที่พบ: $foundCount/$($requiredDlls.Count)" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "ขั้นตอนถัดไป:" -ForegroundColor Yellow
    Write-Host "  1. รัน: python test_connector_auto.py" -ForegroundColor White
    Write-Host "  2. หรือรัน Web App: cd web; python app.py" -ForegroundColor White
} else {
    Write-Host "สถานะ: ยังติดตั้งไม่ครบ - ขาดไฟล์สำคัญ!" -ForegroundColor Red
    Write-Host ""
    Write-Host "วิธีแก้ไข:" -ForegroundColor Yellow
    Write-Host "  1. แตกไฟล์ SDK ZIP ที่ดาวน์โหลดมา" -ForegroundColor White
    Write-Host "  2. หาไฟล์ DLL ที่ขาด" -ForegroundColor White
    Write-Host "  3. คัดลอกไปยัง: $sdkPath" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "ดู INSTALL_SDK_GUIDE.md สำหรับคำแนะนำเพิ่มเติม" -ForegroundColor Gray
}

Write-Host "============================================================" -ForegroundColor Cyan

# แสดงไฟล์ทั้งหมดที่มีในโฟลเดอร์
Write-Host ""
Write-Host "ไฟล์ทั้งหมดใน lib\palmsens:" -ForegroundColor Gray

if (Test-Path $sdkPath) {
    $allFiles = Get-ChildItem $sdkPath -Filter "*.dll"
    if ($allFiles.Count -gt 0) {
        $allFiles | ForEach-Object {
            $sizeKB = [math]::Round($_.Length / 1KB, 1)
            Write-Host "  • $($_.Name) ($sizeKB KB)" -ForegroundColor DarkGray
        }
    } else {
        Write-Host "  (ยังไม่มีไฟล์)" -ForegroundColor DarkGray
    }
}
