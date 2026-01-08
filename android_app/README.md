# 📱 PalmSens Blood Measurement - Android App

แอพ Android แบบ Modern UI ที่เชื่อมต่อกับ Flask Server ด้วย WebView

## ✨ Features

### 🎨 Modern Mobile UI
- **Bottom Navigation** - 4 หน้าหลัก สลับได้ลื่นไหล
- **Custom Dropdown** - เลือกเทคนิคแบบสวยงาม พร้อม icon และคำอธิบาย
- **Toast Notifications** - แจ้งเตือนแบบ modern ไม่บังหน้าจอ
- **Auto Navigation** - เชื่อมต่อแล้วย้ายไปหน้าการวัดอัตโนมัติ
- **Smooth Animations** - Gradient, fade, slide ทุกที่

### 📊 4 หน้าหลัก
1. **🔌 เชื่อมต่อ** - เชื่อมต่อกับเครื่อง PalmSens (Mock mode พร้อมใช้)
2. **🔬 การวัด** - เลือกเทคนิค 11 แบบ, ตั้งค่าพารามิเตอร์, วัดค่า
3. **📈 กราฟ** - ดูกราฟเต็มหน้าจอ, สถิติโดยละเอียด
4. **💾 ข้อมูล** - ส่งออก Excel, บันทึกในเครื่อง, ดูประวัติ 10 ครั้งล่าสุด

---

## 📋 ข้อกำหนด

### ตัวเลือก 1: ใช้ PowerShell Scripts (แนะนำ - ไม่ต้องเปิด Android Studio)
1. **Java JDK 17+** (มาพร้อม Android Studio)
2. **Android SDK** (ติดตั้งผ่าน Android Studio ครั้งแรก)
3. **Gradle** (จะ download อัตโนมัติ)

### ตัวเลือก 2: ใช้ Android Studio
1. **Android Studio** - https://developer.android.com/studio
2. **Android SDK API 24+** (Android 7.0+)
3. **Gradle 8.2+**

---

## 🚀 Quick Start (PowerShell Scripts)

### ขั้นตอนที่ 1: เตรียมโปรเจค (ครั้งแรกเท่านั้น)

```powershell
# 1. เปิด Android Studio ครั้งแรก
# 2. File → Open → เลือกโฟลเดอร์ android_app
# 3. รอ Gradle Sync เสร็จ (จะสร้าง gradlew.bat)
# 4. ปิด Android Studio ได้เลย
```

### ขั้นตอนที่ 2: Build + Install ด้วยคำสั่งเดียว

```powershell
cd android_app

# Build APK และติดตั้งบน emulator ทันที
.\build_and_install.ps1

# หรือแยกทีละขั้นตอน:
# .\build_apk.ps1          # Build เท่านั้น
# .\install_apk.ps1        # Install เท่านั้น
# .\run_emulator.ps1       # เปิด emulator
```

### ขั้นตอนที่ 3: เปิดแอพ

1. Swipe up จากด้านล่าง (App Drawer)
2. หาแอพ **PalmSens Blood Measurement**
3. กดเปิด

---

---

## 🔧 การตั้งค่า Server URL

### สำหรับ Emulator (Default)
URL: `http://10.0.2.2:5000`
- `10.0.2.2` = Localhost ของ PC (จาก emulator)
- **ใช้ได้ทันทีโดยไม่ต้องแก้ไข**

### สำหรับมือถือจริง
URL: `http://192.168.x.x:5000`

**หา IP ของ PC:**
```powershell
ipconfig
# ดูที่ IPv4 Address (เช่น 192.168.1.66)
```

**แก้ไข MainActivity.java:**
```java
// บรรทัดที่ 17
private String serverUrl = "http://192.168.1.66:5000"; // เปลี่ยนเป็น IP ของคุณ
```

**Build ใหม่:**
```powershell
.\build_and_install.ps1
```

---

## 📲 วิธีติดตั้งบนมือถือจริง

### เตรียมมือถือ

1. **เปิด Developer Options:**
   - Settings → About Phone → กด Build Number 7 ครั้ง

2. **เปิด USB Debugging:**
   - Settings → Developer Options → USB Debugging ✓

### วิธีที่ 1: ติดตั้งผ่าน USB + adb

```powershell
# 1. เชื่อมต่อมือถือกับ PC ผ่าน USB
# 2. ยอมรับ "Allow USB Debugging" บนมือถือ

# 3. ติดตั้ง APK
cd android_app
.\install_apk.ps1
```

### วิธีที่ 2: แชร์ไฟล์ APK

1. หาไฟล์ที่: `android_app\app\build\outputs\apk\debug\app-debug.apk`
2. ส่งไฟล์ไปมือถือ (Google Drive, AirDrop, Email, etc.)
3. เปิดไฟล์ APK บนมือถือ
4. อนุญาต "Install Unknown Apps"
5. กด Install

---

## 🎯 การใช้งาน Workflow

### 1. เริ่มต้น

```powershell
# Terminal 1: รัน Flask Server
cd web
python app.py

# Terminal 2: เปิด Emulator (ถ้าต้องการ)
cd android_app
.\run_emulator.ps1

# เปิดแอพบนมือถือ/emulator
```

### 2. ใช้งานในแอพ

**หน้าเชื่อมต่อ (🔌):**
- กด "เชื่อมต่อเครื่อง"
- จะย้ายไปหน้าการวัดอัตโนมัติ

**หน้าการวัด (🔬):**
- เลือกเทคนิคจาก custom dropdown (สวยๆ)
- ตั้งค่าพารามิเตอร์ (แรงดัน, เวลา, ช่วงเวลา)
- กด "เริ่มวัดค่า"
- รอการวัดเสร็จ → ย้ายไปหน้ากราฟอัตโนมัติ

**หน้ากราฟ (📈):**
- ดูกราฟเต็มหน้าจอ
- ดูสถิติ: Max, Min, Mean, Std

**หน้าข้อมูล (💾):**
- ส่งออกข้อมูล Excel
- บันทึกในเครื่อง (LocalStorage)
- ดูประวัติการวัด 10 ครั้งล่าสุด
- ลบข้อมูลทั้งหมด

---

## 🛠️ Troubleshooting

### ปัญหา: แอพไม่เชื่อมต่อ Server

**เช็ค WiFi:**
```powershell
# PC และมือถือต้องอยู่ WiFi เดียวกัน
ipconfig  # ดู IP ของ PC
```

**เช็ค Firewall:**
```powershell
# Windows Defender Firewall
# Allow port 5000 for Python
```

**เช็ค Server:**
```powershell
# Server ต้องรันอยู่
cd web
python app.py
# ดูว่าขึ้น: Running on http://192.168.x.x:5000
```

### ปัญหา: Build ไม่ผ่าน

**ลบ cache:**
```powershell
cd android_app
Remove-Item -Recurse .gradle, app\build
```

**Sync Gradle ใหม่:**
```
เปิด Android Studio → File → Sync Project with Gradle Files
```

### ปัญหา: Emulator ช้า

**เปิด Hardware Acceleration:**
```
Android Studio → AVD Manager → Edit AVD
→ Graphics: Hardware - GLES 2.0
→ RAM: 2048 MB+ 
→ Internal Storage: 2048 MB+
```

---

## 📦 Files สำคัญ

```
android_app/
├── app/
│   ├── src/main/
│   │   ├── java/.../MainActivity.java       # WebView + Server URL
│   │   ├── res/
│   │   │   ├── layout/activity_main.xml    # Layout
│   │   │   ├── values/styles.xml           # Theme (AppCompat)
│   │   │   └── mipmap-*/ic_launcher.png    # App icon
│   │   └── AndroidManifest.xml             # Permissions + Config
│   └── build.gradle                         # Dependencies
├── build.gradle                             # Project config
├── settings.gradle                          # Project name
├── build_apk.ps1                           # Build script
├── install_apk.ps1                         # Install script
├── build_and_install.ps1                   # Build + Install
└── run_emulator.ps1                        # Emulator launcher
```

---

## 🎨 UI Components ที่ใช้

- **Top Bar** - Gradient blue, Status badge
- **Bottom Navigation** - 4 tabs with icons
- **Custom Dropdown** - Card-based technique selector
- **Toast Notifications** - Modern alerts (4 types)
- **Cards** - White rounded cards with shadows
- **Buttons** - Primary, Secondary, Success, Danger
- **Forms** - Clean inputs with focus states
- **Loading** - Spinner overlay
- **Animations** - Fade, Slide, Float, Pulse

---

## 📱 ข้อมูลเทคนิค

### App Info
- **Package:** `com.palmsens.bloodmeasurement`
- **Min SDK:** API 24 (Android 7.0)
- **Target SDK:** API 34 (Android 14)
- **Compile SDK:** API 34
- **Theme:** AppCompat.Light.NoActionBar

### Permissions
```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
<uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
```

### Dependencies
```gradle
implementation 'androidx.appcompat:appcompat:1.6.1'
```

---

## 📚 เอกสารเพิ่มเติม

- [QUICKSTART_ANDROID.md](QUICKSTART_ANDROID.md) - Quick start guide
- [EMULATOR_QUICK.md](EMULATOR_QUICK.md) - Emulator setup
- [RUN_ON_EMULATOR.md](RUN_ON_EMULATOR.md) - Detailed emulator guide
- [../README.md](../README.md) - Main project README

---

**Last Updated:** December 8, 2025  
**Version:** 2.0 (Modern Mobile UI)
   - คลิกขวาที่ `res` → New → Image Asset
   - เลือกรูปภาพ
   - Generate

### เปลี่ยนชื่อแอพ

แก้ไข `app/src/main/res/values/strings.xml`:
```xml
<string name="app_name">ชื่อแอพของคุณ</string>
```

### เปลี่ยน Package Name

1. ใน Android Studio: คลิกขวาที่ `com.palmsens.bloodmeasurement`
2. เลือก **Refactor → Rename**
3. แก้ `applicationId` ใน `app/build.gradle`

### เปิดใช้ Landscape Mode

แก้ไข `AndroidManifest.xml`:
```xml
android:screenOrientation="sensor"
```

---

## 🐛 แก้ปัญหา

### ❌ "ไม่สามารถเชื่อมต่อ"

**สาเหตุ:**
- มือถือกับ PC ไม่ได้อยู่ WiFi เดียวกัน
- Flask Server ไม่ได้รัน
- IP Address ผิด
- Firewall บล็อก

**แก้ไข:**
```powershell
# ตรวจสอบ Firewall
netsh advfirewall firewall add rule name="Flask" dir=in action=allow protocol=TCP localport=5000
```

### ❌ "ERR_CLEARTEXT_NOT_PERMITTED"

**สาเหตุ:** Android 9+ ไม่อนุญาต HTTP (ต้องใช้ HTTPS)

**แก้ไข:** (ทำแล้วใน AndroidManifest.xml)
```xml
android:usesCleartextTraffic="true"
```

### ❌ แอพช้า

**แก้ไข:**
1. ลด Chart refresh rate ใน `app.js`
2. เปิด Hardware Acceleration
3. อัปเดต Android System WebView

---

## 📦 สร้าง Release APK

1. **สร้าง Keystore:**
   ```powershell
   keytool -genkey -v -keystore my-release-key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias my-key-alias
   ```

2. **แก้ไข build.gradle:**
   ```gradle
   signingConfigs {
       release {
           storeFile file("my-release-key.jks")
           storePassword "yourpassword"
           keyAlias "my-key-alias"
           keyPassword "yourpassword"
       }
   }
   ```

3. **Build:**
   ```
   Build → Generate Signed Bundle / APK
   ```

---

## 📊 ขนาดไฟล์

- **APK Size:** ~2-3 MB
- **Installed Size:** ~5-7 MB
- **Min Android:** 7.0 (API 24)
- **Target Android:** 14 (API 34)

---

## 🎯 Features

✅ WebView fullscreen
✅ JavaScript enabled
✅ รองรับ Back button
✅ Auto-reload on resume
✅ Error handling
✅ Portrait mode (เปลี่ยนได้)
✅ Status bar สี #2196F3
✅ Cleartext traffic (HTTP)

---

## 📚 เอกสารเพิ่มเติม

- Android WebView: https://developer.android.com/develop/ui/views/layout/webapps/webview
- Build APK: https://developer.android.com/studio/run
- Sign APK: https://developer.android.com/studio/publish/app-signing
