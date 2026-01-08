# 🚀 สร้าง APK ด้วย Android Studio

## ปัญหา: Gradle wrapper ไม่สมบูรณ์

Gradlew.bat ใช้ไม่ได้เพราะขาด wrapper JAR file

## ✅ วิธีแก้: ใช้ Android Studio

### ขั้นตอน:

1. **เปิด Android Studio**

2. **Import Project:**
   - File → Open
   - เลือกโฟลเดอร์: `C:\Users\warat\Documents\project_t_oak\native_android`
   - คลิก "OK"

3. **รอ Gradle Sync:**
   - Android Studio จะ download Gradle และ dependencies อัตโนมัติ
   - รอ 3-10 นาที (ครั้งแรกจะนานหน่อย)
   - ดูความคืบหน้าที่ด้านล่าง: "Gradle sync"

4. **Build APK:**
   - Build → Build Bundle(s) / APK(s) → Build APK(s)
   - หรือกด Ctrl+F9
   - รอ build เสร็จ (~2-5 นาที)

5. **หา APK:**
   - เมื่อ build สำเร็จ จะมี popup ขึ้นมา
   - คลิก "locate" 
   - หรือไปที่: `app\build\outputs\apk\debug\app-debug.apk`

---

## 🔧 Alternative: Fix Gradle Wrapper

ถ้าต้องการใช้ command line:

### Windows:
```powershell
# ไปที่โฟลเดอร์โปรเจค
cd C:\Users\warat\Documents\project_t_oak\native_android

# ลบ wrapper เดิม
Remove-Item -Force gradle/wrapper/gradle-wrapper.jar -ErrorAction SilentlyContinue

# Download wrapper ใหม่
$url = "https://services.gradle.org/distributions/gradle-8.2-bin.zip"
Invoke-WebRequest -Uri $url -OutFile gradle-8.2.zip

# Extract
Expand-Archive -Force gradle-8.2.zip .
.\gradle-8.2\bin\gradle.bat wrapper

# ลอง build อีกครั้ง
.\gradlew assembleDebug
```

---

## 📱 หลัง Build สำเร็จ

### ไฟล์ APK:
```
native_android\app\build\outputs\apk\debug\app-debug.apk
```

### ขนาด: ~10-15 MB

### ติดตั้ง:
1. Copy APK ไปมือถือ
2. Tap ไฟล์ → Install
3. Allow installation from unknown sources

---

## ⚠️ Troubleshooting

### Gradle Sync Failed
- ตรวจสอบ internet connection
- File → Invalidate Caches → Restart
- ลองอีกครั้ง

### Build Failed - AAPT Error
- ถ้ายังเจอ error Material3
- ดู error message ใน Build tab
- บอกมาได้เลย จะช่วยแก้

### Java Version Issue
- Android Studio ต้องการ JDK 17
- File → Project Structure → SDK Location
- ตรวจสอบ JDK path

---

## ✅ แนะนำ: ใช้ Android Studio

เพราะ:
- ✅ Setup Gradle อัตโนมัติ
- ✅ Download dependencies เอง
- ✅ มี UI สะดวกกว่า command line
- ✅ Debug ง่ายกว่า
- ✅ ดู error ชัดเจนกว่า

**เปิด Android Studio แล้ว import โปรเจค `native_android` ได้เลยครับ!** 🚀
