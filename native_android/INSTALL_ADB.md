# 🔧 ติดตั้ง ADB (Android Debug Bridge)

ADB เป็นเครื่องมือสำหรับสื่อสารระหว่าง PC กับโทรศัพท์ Android

## วิธีที่ 1: ติดตั้ง Android Studio (แนะนำ)

### ข้อดี:
- ✅ มีครบทุกอย่าง (ADB, Build Tools, Emulator)
- ✅ ใช้สำหรับ develop แอพได้
- ✅ อัปเดตอัตโนมัติ

### ขั้นตอน:

1. **ดาวน์โหลด Android Studio**
   - ไปที่: https://developer.android.com/studio
   - ดาวน์โหลดเวอร์ชันล่าสุด (ประมาณ 1 GB)

2. **ติดตั้ง**
   - เปิดไฟล์ .exe ที่ดาวน์โหลด
   - กด Next → Next → Install
   - รอติดตั้งเสร็จ (5-10 นาที)

3. **Setup**
   - เปิด Android Studio
   - ทำ Initial Setup ตามขั้นตอน
   - ดาวน์โหลด SDK components

4. **เพิ่ม ADB เข้า PATH** (ถ้ายังใช้ไม่ได้)
   ```powershell
   # เปิด PowerShell แบบ Administrator
   # เพิ่ม Android SDK path
   $androidSdkPath = "$env:LOCALAPPDATA\Android\Sdk\platform-tools"
   [Environment]::SetEnvironmentVariable("Path", $env:Path + ";$androidSdkPath", "Machine")
   
   # ปิด PowerShell แล้วเปิดใหม่
   ```

---

## วิธีที่ 2: ติดตั้งแค่ Platform Tools (เบา)

### ข้อดี:
- ✅ เล็กมาก (ประมาณ 5 MB)
- ✅ ติดตั้งเร็ว (1 นาที)
- ✅ ใช้แค่ ADB อย่างเดียว

### ขั้นตอน:

1. **ดาวน์โหลด Platform Tools**
   - ไปที่: https://developer.android.com/studio/releases/platform-tools
   - ดาวน์โหลด "SDK Platform-Tools for Windows"
   - ได้ไฟล์: platform-tools_rXX-windows.zip

2. **แตกไฟล์**
   ```
   C:\platform-tools\
   ├── adb.exe
   ├── fastboot.exe
   └── ...
   ```

3. **เพิ่มเข้า PATH**
   
   **วิธีที่ 1 - ใช้ GUI:**
   - กด `Win + R` → พิมพ์ `sysdm.cpl` → Enter
   - Tab "Advanced" → "Environment Variables"
   - ใน "System variables" เลือก "Path" → "Edit"
   - กด "New" → เพิ่ม `C:\platform-tools`
   - กด OK ทุกหน้าต่าง
   - **ปิดและเปิด PowerShell ใหม่**

   **วิธีที่ 2 - ใช้ PowerShell (แบบ Admin):**
   ```powershell
   # เปิด PowerShell แบบ Administrator
   $platformToolsPath = "C:\platform-tools"
   [Environment]::SetEnvironmentVariable("Path", $env:Path + ";$platformToolsPath", "Machine")
   
   # ปิด PowerShell แล้วเปิดใหม่
   ```

4. **ทดสอบ**
   ```powershell
   # เปิด PowerShell ใหม่
   adb version
   ```
   
   ควรเห็น:
   ```
   Android Debug Bridge version 1.0.41
   Version 35.0.2-12147458
   ```

---

## วิธีที่ 3: ใช้ Chocolatey (Package Manager)

ถ้าคุณมี Chocolatey ติดตั้งอยู่แล้ว:

```powershell
# เปิด PowerShell แบบ Administrator
choco install adb
```

---

## ✅ ตรวจสอบว่าติดตั้งสำเร็จ

```powershell
# เปิด PowerShell ใหม่
adb version
```

ถ้าเห็นเวอร์ชัน = สำเร็จ! ✅

---

## 📱 เชื่อมต่อโทรศัพท์

หลังติดตั้ง ADB เสร็จ:

### 1. เปิด USB Debugging บนโทรศัพท์

```
Settings → About Phone → แตะ Build Number 7 ครั้ง
Settings → Developer Options → USB Debugging (เปิด)
```

### 2. เสียบโทรศัพท์เข้า PC

ใช้สาย USB (ควรเป็นสายดีๆ ที่รองรับ data)

### 3. อนุญาต USB Debugging

บนโทรศัพท์จะขึ้นข้อความ:
```
Allow USB debugging?
The computer's RSA key fingerprint is: ...
[✓] Always allow from this computer
[Cancel] [OK]
```
กด **OK**

### 4. ตรวจสอบการเชื่อมต่อ

```powershell
adb devices
```

ควรเห็น:
```
List of devices attached
XXXXXXXXXX      device
```

✅ เห็น "device" = เชื่อมต่อสำเร็จ!

---

## ❓ Troubleshooting

### ปัญหา: ไม่เห็นอุปกรณ์

```powershell
adb devices
# List of devices attached
# (ว่างเปล่า)
```

**วิธีแก้:**
1. ตรวจสอบ USB Debugging เปิดแล้ว
2. ลองสาย USB อื่น
3. ลองเสียบ USB port อื่น
4. Restart ADB:
   ```powershell
   adb kill-server
   adb start-server
   adb devices
   ```

### ปัญหา: เห็น "unauthorized"

```powershell
adb devices
# List of devices attached
# XXXXXXXXXX      unauthorized
```

**วิธีแก้:**
1. ถอดสาย USB
2. ไปที่โทรศัพท์: Settings → Developer Options → Revoke USB debugging authorizations
3. เสียบสายใหม่
4. อนุญาต USB debugging อีกครั้ง

### ปัญหา: adb ยังใช้ไม่ได้หลังติดตั้ง

**วิธีแก้:**
1. **ปิด PowerShell แล้วเปิดใหม่** (สำคัญมาก!)
2. หรือ Restart เครื่อง
3. ตรวจสอบ PATH:
   ```powershell
   $env:Path -split ';' | Select-String 'platform-tools'
   # หรือ
   $env:Path -split ';' | Select-String 'Android'
   ```

---

## 🎯 พร้อมแล้ว!

หลังติดตั้ง ADB เสร็จ สามารถ:

1. **Build และติดตั้ง Android App:**
   ```powershell
   cd C:\Users\warat\Documents\project_t_oak\native_android
   .\build_for_mobile.ps1
   ```

2. **เช็คอุปกรณ์:**
   ```powershell
   adb devices
   ```

3. **ติดตั้ง APK:**
   ```powershell
   adb install path\to\app.apk
   ```

---

## 📚 คำสั่ง ADB ที่มีประโยชน์

```powershell
# เช็คอุปกรณ์
adb devices

# ดู log
adb logcat

# Restart ADB
adb kill-server
adb start-server

# ติดตั้ง APK (แทนที่เดิม)
adb install -r app.apk

# ถอน APK
adb uninstall com.package.name

# เข้า shell
adb shell
```

ติดตั้งเสร็จแล้วบอกผมนะครับ!
