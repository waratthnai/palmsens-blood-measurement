# 📋 Quick Reference

## 🚀 รันโปรเจค

### Flask Server
```powershell
cd web
python app.py
```

### Android Emulator
```powershell
cd android_app
.\run_emulator.ps1
```

### Build + Install APK
```powershell
cd android_app
.\build_and_install.ps1
```

---

## 📱 URL สำหรับเชื่อมต่อ

| Device | URL |
|--------|-----|
| PC Browser | http://localhost:5000 |
| Android Emulator | http://10.0.2.2:5000 |
| มือถือจริง | http://192.168.x.x:5000 |

**หา IP ของ PC:**
```powershell
ipconfig  # ดูที่ IPv4 Address
```

---

## 🔧 Commands สำคัญ

### Python
```powershell
# ติดตั้ง packages
pip install flask flask-cors pandas numpy matplotlib openpyxl

# เช็ค Python version
python --version

# รัน Flask
python web/app.py
```

### Android
```powershell
# Build APK
cd android_app
.\build_apk.ps1

# Install APK
.\install_apk.ps1

# Build + Install
.\build_and_install.ps1

# Run emulator
.\run_emulator.ps1
```

---

## 📊 เทคนิคการวัด 11 แบบ

| Icon | ชื่อ | ย่อ |
|------|------|-----|
| ⏱️ | Chronoamperometry | CA |
| 🔄 | Cyclic Voltammetry | CV |
| 📈 | Linear Sweep Voltammetry | LSV |
| ⚡ | Differential Pulse Voltammetry | DPV |
| 〰️ | Square Wave Voltammetry | SWV |
| 📊 | Normal Pulse Voltammetry | NPV |
| ~ | AC Voltammetry | ACV |
| 🔋 | Potentiometry | POT |
| 🔓 | Open Circuit Potentiometry | OCP |
| ⚡ | Fast Amperometry | FAM |
| 📡 | Impedance Spectroscopy | EIS |

---

## 🎨 UI Features

### Bottom Navigation (4 หน้า)
1. 🔌 **เชื่อมต่อ** - เชื่อมต่ออุปกรณ์
2. 🔬 **การวัด** - เลือกเทคนิคและวัดค่า
3. 📈 **กราฟ** - ดูผลลัพธ์แบบละเอียด
4. 💾 **ข้อมูล** - ส่งออกและจัดการข้อมูล

### Toast Notifications
- ✅ **Success** (สีเขียว)
- ❌ **Error** (สีแดง)
- ⚠️ **Warning** (สีเหลือง)
- ℹ️ **Info** (สีน้ำเงิน)

### Custom Dropdown
- Icon emoji แต่ละเทคนิค
- Title + Subtitle
- Gradient background ตัวที่เลือก
- Smooth animations

---

## 🐛 Troubleshooting

### แอพไม่เชื่อมต่อ
1. เช็ค WiFi - PC และมือถือต้องเครือข่ายเดียวกัน
2. เช็ค Firewall - อนุญาต port 5000
3. เช็ค IP - ใช้ `ipconfig` หา IP ที่ถูกต้อง

### Build Android ล้มเหลว
```powershell
# ลบ cache
Remove-Item -Recurse .gradle, app\build

# Sync ใหม่ใน Android Studio
File → Sync Project with Gradle Files
```

### Server ไม่ทำงาน
```powershell
# เช็ค packages
pip list | grep flask

# ติดตั้งใหม่
pip install --force-reinstall flask flask-cors
```

---

## 📁 ไฟล์สำคัญ

```
project_t_oak/
├── web/
│   ├── app.py                  # Flask server
│   ├── templates/index.html    # UI
│   ├── static/css/style.css    # Styles
│   └── static/js/app.js        # Frontend logic
├── android_app/
│   ├── app/src/main/java/.../MainActivity.java  # Android main
│   └── *.ps1                   # Build scripts
├── src/
│   ├── palmsens_connector.py   # SDK connector
│   ├── measurement.py          # Measurement logic
│   └── data_processor.py       # Data processing
└── docs/                       # Documentation
```

---

## 🔗 เอกสารที่เกี่ยวข้อง

- [README.md](../README.md) - Main documentation
- [CHANGELOG.md](../CHANGELOG.md) - Version history
- [android_app/README.md](../android_app/README.md) - Android guide
- [web/README.md](../web/README.md) - Web server guide

---

**Last Updated:** December 8, 2025  
**Version:** 2.0
