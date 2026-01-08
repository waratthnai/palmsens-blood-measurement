# 📱 วิธีรันบน Android Emulator

## 🎯 ขั้นตอนที่ 1: สร้าง Emulator

### ใน Android Studio:

1. **เปิด Device Manager:**
   ```
   ด้านขวาบน → คลิกไอคอน Device Manager
   หรือ Tools → Device Manager
   ```

2. **สร้าง Virtual Device:**
   ```
   คลิก "Create Device"
   ```

3. **เลือกอุปกรณ์:**
   ```
   Phone → Pixel 6 (แนะนำ)
   หรือเลือกรุ่นอื่นก็ได้
   คลิก Next
   ```

4. **เลือก System Image:**
   ```
   เลือก API Level 34 (Android 14) หรือ API Level 30+ 
   คลิก Download (ถ้ายังไม่มี)
   รอดาวน์โหลด (500MB-1GB)
   คลิก Next
   ```

5. **ตั้งชื่อ:**
   ```
   ชื่อ: Pixel_6_API_34
   คลิก Finish
   ```

---

## 🚀 ขั้นตอนที่ 2: รันบน Emulator

### วิธีที่ 1: กดปุ่ม Run (ง่ายสุด)

1. **เปิดโปรเจค android_app ใน Android Studio**

2. **รอ Gradle sync เสร็จ**

3. **เปิด Emulator:**
   ```
   Device Manager → คลิกปุ่ม ▶ (Play) ข้างชื่อ emulator
   รอ emulator boot (30-60 วินาที)
   ```

4. **รันแอพ:**
   ```
   คลิกปุ่ม Run (สีเขียว ▶) ด้านบนขวา
   หรือกด Shift + F10
   ```

5. **เลือก Device:**
   ```
   เลือก Emulator ที่สร้างไว้
   คลิก OK
   ```

6. **รอ install + launch:**
   ```
   รอ 10-30 วินาที
   แอพจะเปิดบน emulator อัตโนมัติ
   ```

---

### วิธีที่ 2: ใช้ Command Line

```powershell
# 1. เปิด Emulator
cd C:\Users\warat\AppData\Local\Android\Sdk\emulator
.\emulator -avd Pixel_6_API_34

# 2. รัน Gradle (terminal ใหม่)
cd C:\Users\warat\Documents\project_t_oak\android_app
.\gradlew installDebug

# 3. เปิดแอพบน emulator
adb shell am start -n com.palmsens.bloodmeasurement/.MainActivity
```

---

## 🔧 ขั้นตอนที่ 3: ตั้งค่า Network

### ⚠️ สำคัญ: Emulator ใช้ IP พิเศษ!

**ปัญหา:** Emulator ไม่สามารถใช้ `192.168.1.66` ได้

**วิธีแก้:** ใช้ `10.0.2.2` แทน `localhost`

### แก้ไข MainActivity.java:

เปิดไฟล์: `app/src/main/java/com/palmsens/bloodmeasurement/MainActivity.java`

**เปลี่ยนบรรทัดที่ 12:**

```java
// สำหรับ Emulator
private String serverUrl = "http://10.0.2.2:5000";

// สำหรับมือถือจริง (comment ไว้ก่อน)
// private String serverUrl = "http://192.168.1.66:5000";
```

**หมายเหตุ:**
- `10.0.2.2` = localhost ของ PC (เห็นจาก emulator)
- `localhost` = emulator เอง (ใช้ไม่ได้!)
- `192.168.1.66` = PC บน WiFi (ใช้กับมือถือจริง)

---

## ✅ ขั้นตอนที่ 4: ทดสอบ

1. **รัน Flask Server บน PC:**
   ```powershell
   cd C:\Users\warat\Documents\project_t_oak\web
   python app.py
   ```
   
   จะเห็น:
   ```
   * Running on http://127.0.0.1:5000
   * Running on http://192.168.1.66:5000
   ```

2. **รันแอพบน Emulator** (ตามขั้นตอนที่ 2)

3. **ควรเห็น:**
   - แอพโหลด Web App สำเร็จ
   - แสดงหน้า PalmSens Blood Measurement
   - เชื่อมต่อกับ Flask Server ได้

---

## 🐛 แก้ปัญหา

### ❌ Emulator ไม่ boot

**สาเหตุ:**
- VT-x/AMD-V ไม่เปิด
- Hyper-V conflict

**แก้:**
```powershell
# ตรวจสอบ Virtualization
systeminfo | findstr /i "virtualization"

# ปิด Hyper-V (ถ้าเปิดอยู่)
bcdedit /set hypervisorlaunchtype off
# รีสตาร์ท PC
```

### ❌ "Cannot connect to server"

**เช็ค:**
```powershell
# 1. Flask Server รันอยู่ไหม
curl http://localhost:5000

# 2. Firewall
netsh advfirewall firewall add rule name="Flask" dir=in action=allow protocol=TCP localport=5000

# 3. ใช้ 10.0.2.2 ใน MainActivity.java ไหม
```

### ❌ Emulator ช้า

**แก้:**
1. เพิ่ม RAM: Device Manager → Edit → Advanced → RAM: 2048 MB+
2. เปิด Hardware Acceleration: Graphics: Hardware - GLES 2.0
3. ใช้ x86_64 image (เร็วกว่า ARM)

### ❌ "Gradle sync failed"

**แก้:**
```
File → Invalidate Caches → Invalidate and Restart
```

---

## 💡 Tips

### เร่งความเร็ว Emulator:

1. **Enable Hardware Acceleration:**
   ```
   AVD Manager → Edit → Advanced Settings
   ✅ Graphics: Hardware - GLES 2.0
   ✅ Boot option: Cold boot
   ```

2. **เพิ่ม RAM:**
   ```
   RAM: 2048 MB หรือมากกว่า
   VM heap: 256 MB+
   ```

3. **ใช้ x86_64 Image:**
   ```
   ระบบ Intel/AMD จะเร็วกว่า ARM มาก
   ```

### Hot Reload:

เมื่อแก้โค้ด:
```
กดปุ่ม Run อีกครั้ง
หรือ Run → Apply Changes (Ctrl + F10)
```

### View Logcat:

ดู error/debug log:
```
View → Tool Windows → Logcat
```

---

## 📋 Checklist

**ก่อนรันบน Emulator:**
- [ ] สร้าง Virtual Device แล้ว
- [ ] ดาวน์โหลด System Image แล้ว
- [ ] แก้ serverUrl เป็น `http://10.0.2.2:5000`
- [ ] Flask Server รันบน PC แล้ว
- [ ] Gradle sync เสร็จแล้ว

**ถ้าจะทดสอบบนมือถือจริงหลังจากนี้:**
- [ ] เปลี่ยน serverUrl เป็น `http://192.168.1.66:5000`
- [ ] Build APK ใหม่
- [ ] มือถือและ PC อยู่ WiFi เดียวกัน

---

## 🎯 สรุป

**สำหรับ Emulator:**
```java
private String serverUrl = "http://10.0.2.2:5000";
```

**สำหรับมือถือจริง:**
```java
private String serverUrl = "http://192.168.1.66:5000";
```

**วิธีสลับ:**
1. แก้ MainActivity.java
2. กดปุ่ม Run
3. เสร็จ!

---

## 🚀 Quick Start

```powershell
# 1. รัน Flask Server
cd C:\Users\warat\Documents\project_t_oak\web
python app.py

# 2. เปิด Android Studio
# 3. เปิดโปรเจค android_app
# 4. รอ Gradle sync
# 5. Device Manager → เปิด emulator
# 6. กดปุ่ม Run (▶)
# 7. เลือก emulator
# 8. รอ install
# 9. เสร็จ! 🎉
```

---

**มีปัญหา?** อ่าน section "แก้ปัญหา" ด้านบน
