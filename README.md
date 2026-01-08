# 🩸 PalmSens Blood Measurement System

ระบบวัดค่าในเลือดด้วย PalmSens พร้อม Web App และ Mobile App (Android)

## 🌟 คุณสมบัติ

- 🔬 **11 เทคนิคการวัด** - CA, CV, LSV, DPV, SWV, NPV, ACV, POT, OCP, FAM, EIS
- 📱 **Mobile App** - Android WebView App สำหรับใช้งานบนมือถือ
- 🌐 **Web Interface** - Modern responsive UI พร้อม Toast notifications
- 📊 **กราฟแบบ Real-time** - แสดงผลด้วย Chart.js
- 💾 **ส่งออกข้อมูล** - Export เป็น Excel
- 🎨 **UI สวยงาม** - Bottom Navigation, Custom Dropdown, Animations
- 🔄 **Mock Mode** - ทดสอบได้ทันทีโดยไม่ต้องมีเครื่องจริง

## 📋 สิ่งที่ต้องเตรียม

### 1. สำหรับ Web Server
- Python 3.8+
- Packages: `flask`, `flask-cors`, `pandas`, `numpy`, `matplotlib`, `openpyxl`
- .NET Framework 4.7.2+ (สำหรับ PalmSens SDK - Windows เท่านั้น)

### 2. สำหรับ Android App (ถ้าต้องการ build เอง)
- Android Studio
- JDK 17+
- Android SDK API 24+ (Android 7.0+)

### 3. ฮาร์ดแวร์ (ถ้าต้องการใช้เครื่องจริง)
- เครื่อง PalmSens (EmStatPico)
- สาย USB
- เซ็นเซอร์วัดค่าในเลือด

---

## 🚀 Quick Start

### วิธีที่ 1: รัน Web Server (แนะนำเริ่มต้น)

```powershell
# 1. ติดตั้ง dependencies
pip install flask flask-cors pandas numpy matplotlib openpyxl

# 2. รัน server
cd web
python app.py

# 3. เปิดบราวเซอร์ไปที่
http://localhost:5000
```

### วิธีที่ 2: ใช้ Android App

```powershell
# 1. รัน Flask Server ก่อน (ตามขั้นตอนด้านบน)

# 2. ติดตั้ง APK บนมือถือ
# - ดาวน์โหลด app-debug.apk จาก android_app/app/build/outputs/apk/debug/
# - หรือใช้ emulator: cd android_app ; .\run_emulator.ps1

# 3. เชื่อมต่อ WiFi เดียวกันกับ PC
# - มือถือจะเข้า http://192.168.x.x:5000
```

---

## 📱 Android App Features

### 🎨 Modern UI/UX
- **Bottom Navigation** - 4 หน้าหลัก (เชื่อมต่อ, การวัด, กราฟ, ข้อมูล)
- **Custom Dropdown** - เลือกเทคนิคแบบสวยงาม พร้อม icon และคำอธิบาย
- **Toast Notifications** - แจ้งเตือนแบบ modern (ไม่ใช่ alert)
- **Auto Navigation** - เชื่อมต่อสำเร็จ → ย้ายไปหน้าการวัดอัตโนมัติ
- **Gradient & Animations** - Smooth transitions ทุกที่

### 📊 หน้าหลักทั้ง 4
1. **🔌 เชื่อมต่อ** - เชื่อมต่อกับเครื่อง PalmSens
2. **🔬 การวัด** - เลือกเทคนิค ตั้งค่าพารามิเตอร์ และวัดค่า
3. **📈 กราฟ** - ดูกราฟเต็มหน้าจอ พร้อมสถิติโดยละเอียด
4. **💾 ข้อมูล** - ส่งออก Excel, บันทึกในเครื่อง, ดูประวัติ

---

---

## 🛠️ Development Guide

### โครงสร้างโปรเจค

```
project_t_oak/
├── web/                          # Flask Web Server
│   ├── app.py                    # Main Flask app
│   ├── templates/
│   │   └── index.html           # Mobile-optimized UI
│   ├── static/
│   │   ├── css/style.css        # Modern responsive CSS
│   │   ├── js/app.js            # Frontend logic
│   │   └── icons/               # PWA icons
│   └── README.md
├── android_app/                  # Android WebView App
│   ├── app/
│   │   ├── src/main/
│   │   │   ├── java/.../MainActivity.java
│   │   │   ├── res/             # UI resources
│   │   │   └── AndroidManifest.xml
│   │   └── build.gradle
│   ├── build_apk.ps1            # Build script
│   ├── install_apk.ps1          # Install script
│   ├── build_and_install.ps1   # One-command workflow
│   └── run_emulator.ps1         # Emulator launcher
├── src/                          # Python backend
│   ├── palmsens_connector.py    # PalmSens SDK connector
│   ├── measurement.py           # Measurement logic
│   └── data_processor.py        # Data processing
├── data/                         # Exported data
└── docs/                         # Documentation
```

### ติดตั้ง Dependencies

```powershell
# Python packages
pip install flask flask-cors pandas numpy matplotlib openpyxl

# หรือใช้ requirements.txt
pip install -r requirements.txt
```

### รัน Web Server

```powershell
# Development mode (auto-reload)
cd web
python app.py

# Server จะรันที่:
# - PC: http://localhost:5000
# - Mobile: http://192.168.x.x:5000
```

### Build Android APK

**ใช้ PowerShell Scripts (แนะนำ):**
```powershell
cd android_app

# Build เท่านั้น
.\build_apk.ps1

# Build + Install to emulator
.\build_and_install.ps1

# Run emulator
.\run_emulator.ps1
```

**ใช้ Android Studio:**
1. เปิดโฟลเดอร์ `android_app`
2. Build → Build Bundle(s) / APK(s) → Build APK(s)
3. APK จะอยู่ที่ `app/build/outputs/apk/debug/app-debug.apk`

---

## 📊 เทคนิคการวัดที่รองรับ

| Icon | เทคนิค | ย่อ | คำอธิบาย |
|------|--------|-----|----------|
| ⏱️ | **Chronoamperometry** | CA | วัดกระแสที่แรงดันคงที่ |
| 🔄 | **Cyclic Voltammetry** | CV | สแกนแรงดันไปกลับ |
| 📈 | **Linear Sweep Voltammetry** | LSV | สแกนแรงดันทิศทางเดียว |
| ⚡ | **Differential Pulse Voltammetry** | DPV | พัลส์แบบ Differential |
| 〰️ | **Square Wave Voltammetry** | SWV | คลื่นสี่เหลี่ยม |
| 📊 | **Normal Pulse Voltammetry** | NPV | พัลส์แบบปกติ |
| ~ | **AC Voltammetry** | ACV | ใช้ AC signal |
| 🔋 | **Potentiometry** | POT | วัดแรงดัน |
| 🔓 | **Open Circuit Potentiometry** | OCP | วัดแรงดันวงจรเปิด |
| ⚡ | **Fast Amperometry** | FAM | วัดกระแสเร็ว |
| 📡 | **Impedance Spectroscopy** | EIS | วัด Impedance |

---

## 🔧 Troubleshooting

### Web Server ไม่ทำงาน
```powershell
# ตรวจสอบ Python packages
pip list | grep flask

# ติดตั้งใหม่
pip install --force-reinstall flask flask-cors
```

### Android App ไม่เชื่อมต่อ Server
1. ตรวจสอบ WiFi - มือถือกับ PC ต้องอยู่เครือข่ายเดียวกัน
2. ตรวจสอบ Firewall - อนุญาต port 5000
3. ตรวจสอบ IP ที่ `MainActivity.java`:
   ```java
   private String serverUrl = "http://192.168.1.66:5000";
   ```

### APK Build ล้มเหลว
```powershell
# ลบ Gradle cache แล้ว sync ใหม่
cd android_app
Remove-Item -Recurse -Force .gradle, app/build
.\gradlew.bat clean

# เปิด Android Studio → File → Sync Project with Gradle Files
```

### Emulator ช้า
```powershell
# ใช้ hardware acceleration
# Android Studio → AVD Manager → Edit AVD → Graphics: Hardware - GLES 2.0
```

---

## 📖 เอกสารเพิ่มเติม

- [📱 Android App Guide](android_app/README.md) - คู่มือ Android App
- [🌐 Web Server Guide](web/README.md) - คู่มือ Flask Server
- [📋 Quick Start](docs/QUICKSTART.md) - เริ่มต้นอย่างรวดเร็ว
- [🧪 Testing Guide](docs/TESTING_WITHOUT_DEVICE.md) - ทดสอบแบบ Mock

---

## 📝 License

MIT License - ใช้งานได้อย่างอิสระ

## 👨‍💻 Developer

สร้างด้วย ❤️ สำหรับการวัดค่าในเลือดด้วย PalmSens

---

## 🆘 ขอความช่วยเหลือ

หากมีปัญหาหรือคำถาม:
1. เช็ค [docs/](docs/) สำหรับเอกสารโดยละเอียด
2. ดูตัวอย่างใน [docs/EXAMPLES.md](docs/EXAMPLES.md)
3. อ่าน Troubleshooting ด้านบน

---

**Last Updated:** December 8, 2025
**Version:** 2.0 (Mobile + Web)
- ✅ แสดงผลแบบ Real-time
- ✅ บันทึกข้อมูลเป็น CSV/Excel
- ✅ GUI ที่ใช้งานง่าย
- ⏳ REST API (วางแผนในอนาคต)

## 🔧 การแก้ปัญหา

### ปัญหา: ไม่พบ PalmSens SDK
- ตรวจสอบว่าได้ clone PalmSens_SDK แล้ว
- อัพเดท path ใน `palmsens_connector.py`

### ปัญหา: pythonnet ติดตั้งไม่ได้
- ติดตั้ง .NET Framework ก่อน
- ใช้ pip install pythonnet --upgrade

### ปัญหา: เชื่อมต่อเครื่องไม่ได้
- ตรวจสอบ COM port ที่ถูกต้อง
- ตรวจสอบ driver ของเครื่อง PalmSens

## 📝 หมายเหตุ

- โปรเจคนี้ใช้ PalmSens SDK.NET ผ่าน pythonnet
- รองรับ Windows เป็นหลัก (เนื่องจาก .NET)
- ข้อมูลที่วัดได้จะถูกบันทึกในโฟลเดอร์ `data/`

## 📞 ติดต่อ & สนับสนุน

หากมีปัญหาหรือคำถาม:
- ดู documentation ของ PalmSens: https://www.palmsens.com/
- ดู GitHub repo: https://github.com/PalmSens/PalmSens_SDK
