# ⚡ Quick Reference: รันบน Emulator

## 🎯 แบบเร็ว (3 ขั้นตอน)

### 1. สร้าง AVD (ครั้งเดียว)
```
Android Studio → Device Manager → Create Device
→ Pixel 6 → API 34 → Finish
```

### 2. เปิด Emulator
```
Device Manager → กดปุ่ม ▶ ข้าง AVD
```

### 3. รันแอพ
```
กดปุ่ม Run (▶) ใน Android Studio
```

---

## 📝 สำคัญ: เปลี่ยน URL

**ก่อนรันบน Emulator:**

ไฟล์: `MainActivity.java` (บรรทัด 12-14)

```java
// เปิดบรรทัดนี้ (Emulator)
private String serverUrl = "http://10.0.2.2:5000";

// ปิดบรรทัดนี้ (มือถือจริง)
// private String serverUrl = "http://192.168.1.66:5000";
```

**ก่อน Build APK ติดตั้งมือถือจริง:**

```java
// ปิดบรรทัดนี้ (Emulator)
// private String serverUrl = "http://10.0.2.2:5000";

// เปิดบรรทัดนี้ (มือถือจริง)
private String serverUrl = "http://192.168.1.66:5000";
```

---

## 🚀 PowerShell Script

```powershell
# เปิด Emulator อัตโนมัติ
cd android_app
.\run_emulator.ps1
```

---

## 🔧 Command Line (ทางเลือก)

```powershell
# 1. รัน Flask Server
cd web
python app.py

# 2. เปิด Emulator (terminal ใหม่)
cd %LOCALAPPDATA%\Android\Sdk\emulator
.\emulator -avd Pixel_6_API_34

# 3. Build + Install (terminal ใหม่)
cd android_app
.\gradlew installDebug

# 4. Launch แอพ
adb shell am start -n com.palmsens.bloodmeasurement/.MainActivity
```

---

## ✅ Checklist

ก่อนรัน:
- [ ] สร้าง AVD แล้ว (ครั้งเดียว)
- [ ] แก้ serverUrl เป็น `10.0.2.2` แล้ว
- [ ] รัน Flask Server แล้ว (`python web/app.py`)
- [ ] Gradle sync เสร็จแล้ว

---

## 🐛 แก้ปัญหาด่วน

**Cannot connect:**
```java
// เช็ค URL ใน MainActivity.java
private String serverUrl = "http://10.0.2.2:5000"; // ต้องเป็น 10.0.2.2
```

**Emulator ช้า:**
```
AVD Manager → Edit → Advanced
RAM: 2048 MB+
Graphics: Hardware - GLES 2.0
```

**Gradle sync failed:**
```
File → Invalidate Caches → Invalidate and Restart
```

---

## 📱 IP Address Reference

| สถานการณ์ | URL | หมายเหตุ |
|----------|-----|---------|
| Emulator | `http://10.0.2.2:5000` | localhost ของ PC |
| มือถือจริง (WiFi) | `http://192.168.1.66:5000` | IP ของ PC |
| Desktop Browser | `http://localhost:5000` | ทดสอบบน PC |

---

## 💡 Tips

**ทดสอบเร็ว:**
1. ใช้ Emulator ก่อน (ไม่ต้องมือถือ)
2. แก้โค้ด → กด Run → เห็นผลทันที
3. พอเสร็จแล้วค่อย Build APK ให้มือถือจริง

**Debug:**
```
View → Tool Windows → Logcat
```

**Hot Reload:**
```
Run → Apply Changes (Ctrl + F10)
```

---

📚 **คู่มือเต็ม:** `RUN_ON_EMULATOR.md`
