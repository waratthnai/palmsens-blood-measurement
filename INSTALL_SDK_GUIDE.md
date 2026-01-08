# คู่มือติดตั้ง PalmSens SDK DLL

## 📋 ขั้นตอนการติดตั้ง

### 1. ดาวน์โหลด SDK (ทำแล้ว ✅)
- ลิงก์: https://assets.palmsens.com/app/uploads/2021/10/PalmSens-SDK-for-WinForms-5.9.zip

### 2. แตกไฟล์ ZIP
แตกไฟล์ที่ดาวน์โหลดมา (PalmSens-SDK-for-WinForms-5.9.zip)

### 3. หาไฟล์ DLL ที่ต้องการ
ใน SDK ที่แตกออกมา หาไฟล์ DLL เหล่านี้:

**ไฟล์หลัก (จำเป็น):**
- ✅ PalmSens.Core.dll
- ✅ PalmSens.Techniques.dll  ← **สำคัญมาก!**
- ✅ PalmSens.Devices.dll
- ✅ PalmSens.Comm.dll
- ✅ PalmSens.DataFiles.dll

**ไฟล์เสริม (ควรมี):**
- WinUSBNet.dll
- MathNet.Numerics.dll
- Newtonsoft.Json.dll
- System.*.dll (ต่างๆ)

### 4. คัดลอกไฟล์ DLL ไปยัง:
```
C:\Users\warat\Documents\project_t_oak\lib\palmsens\
```

ไฟล์ DLL ทั้งหมดต้องอยู่ในโฟลเดอร์นี้

### 5. ตรวจสอบว่าติดตั้งสำเร็จ
รันคำสั่ง PowerShell:
```powershell
cd C:\Users\warat\Documents\project_t_oak
.\check_palmsens_sdk.ps1
```

---

## 🚀 วิธีแตกไฟล์อัตโนมัติ (PowerShell)

```powershell
# ไปที่โฟลเดอร์ที่มีไฟล์ ZIP
cd C:\Users\warat\Downloads
# หรือเปลี่ยนเป็นตำแหน่งที่คุณบันทึกไฟล์

# แตกไฟล์
Expand-Archive -Path "PalmSens-SDK-for-WinForms-5.9.zip" -DestinationPath ".\PalmSens-SDK-Temp" -Force

# คัดลอก DLL ไป lib\palmsens
$sourcePath = ".\PalmSens-SDK-Temp"
$targetPath = "C:\Users\warat\Documents\project_t_oak\lib\palmsens"

# หาไฟล์ DLL ทั้งหมด
Get-ChildItem -Path $sourcePath -Filter "*.dll" -Recurse | 
    Where-Object { $_.Name -like "PalmSens*" -or $_.Name -eq "WinUSBNet.dll" } | 
    Copy-Item -Destination $targetPath -Force

Write-Host "✅ คัดลอกเสร็จแล้ว!"
```

---

## 📝 หมายเหตุ

- ไฟล์ DLL อาจอยู่ในโฟลเดอร์ย่อยของ SDK (เช่น `bin\Debug` หรือ `Libraries`)
- ให้คัดลอกไฟล์ DLL ทั้งหมดที่มีชื่อขึ้นต้นด้วย "PalmSens"
- ถ้าไม่แน่ใจว่าไฟล์อยู่ที่ไหน ให้หาใน SDK ด้วยการค้นหา "*.dll"

---

## 🧪 ทดสอบหลังติดตั้ง

```powershell
cd C:\Users\warat\Documents\project_t_oak
python test_connector_auto.py
```

ถ้าเห็นข้อความ "SDK_LOADED = True" แสดงว่าติดตั้งสำเร็จ!
