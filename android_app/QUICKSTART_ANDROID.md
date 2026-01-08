# 🚀 คู่มือสร้าง Android App แบบเร็ว

## 📋 สิ่งที่ต้องเตรียม

1. ✅ **Android Studio** - ดาวน์โหลด: https://developer.android.com/studio
2. ✅ **IP Address ของ PC** - รัน Flask Server
3. ✅ **มือถือ Android 7.0+**

---

## ⚡ 3 ขั้นตอนสร้าง APK

### ขั้นที่ 1: เปิดโปรเจคใน Android Studio

```
1. เปิด Android Studio
2. File → Open
3. เลือกโฟลเดอร์: android_app
4. รอ Gradle sync เสร็จ (ครั้งแรกใช้เวลา 5-10 นาที)
```

### ขั้นที่ 2: แก้ Server URL

**หา IP ของ PC:**
```powershell
ipconfig
```
ดูที่ `IPv4 Address` เช่น `192.168.1.100`

**แก้ไขไฟล์:** `app/src/main/java/com/palmsens/bloodmeasurement/MainActivity.java`

เปลี่ยนบรรทัดที่ 12:
```java
private String serverUrl = "http://192.168.1.100:5000"; // ใส่ IP ของคุณ
```

### ขั้นที่ 3: Build APK

```
1. คลิก Build → Build Bundle(s) / APK(s) → Build APK(s)
2. รอ build เสร็จ (1-3 นาที)
3. คลิก "locate" เมื่อเสร็จ
```

**APK อยู่ที่:** `app/build/outputs/apk/debug/app-debug.apk`

---

## 📲 ติดตั้งบนมือถือ

### วิธีที่ 1: USB (แนะนำ)

```
1. เปิด Developer Options บนมือถือ
   Settings → About Phone → กด Build Number 7 ครั้ง
   
2. เปิด USB Debugging
   Settings → Developer Options → USB Debugging
   
3. เชื่อมต่อ USB กับ PC

4. ใน Android Studio กดปุ่ม Run (สีเขียว)

5. เลือกมือถือของคุณ
```

### วิธีที่ 2: APK File

```
1. ส่งไฟล์ app-debug.apk ไปยังมือถือ (Line, Email, USB)

2. เปิดไฟล์บนมือถือ

3. อนุญาต "Install from Unknown Sources"

4. กด Install
```

---

## ✅ ทดสอบแอพ

### 1. รัน Flask Server บน PC:

```powershell
cd web
python app.py
```

จะแสดงว่า:
```
* Running on http://192.168.1.100:5000
```

### 2. เปิดแอพบนมือถือ

- มือถือและ PC ต้องอยู่ WiFi เดียวกัน
- แอพจะเชื่อมต่ออัตโนมัติ
- ใช้งานเหมือน Web App

---

## 🐛 แก้ปัญหาเบื้องต้น

### ❌ "Cannot connect"

**เช็ค:**
```powershell
# 1. IP ถูกต้องไหม
ipconfig

# 2. Flask Server รันอยู่ไหม
# ต้องเห็น "Running on http://..."

# 3. Firewall
netsh advfirewall firewall add rule name="Flask" dir=in action=allow protocol=TCP localport=5000
```

### ❌ "Gradle sync failed"

**แก้:**
```
1. File → Invalidate Caches → Invalidate and Restart
2. ลบโฟลเดอร์ .gradle และ .idea
3. เปิดโปรเจคใหม่
```

### ❌ APK ติดตั้งไม่ได้

**แก้:**
```
1. Settings → Security → เปิด "Unknown Sources"
2. หรือ Settings → Apps → Special Access → Install Unknown Apps
```

---

## 🎯 ขั้นตอนสำหรับผู้เริ่มต้น

### ติดตั้ง Android Studio ครั้งแรก:

1. ดาวน์โหลด: https://developer.android.com/studio
2. เปิดไฟล์ติดตั้ง
3. Next, Next, Next, Install
4. เปิด Android Studio ครั้งแรก
5. เลือก "Standard" installation
6. รอดาวน์โหลด SDK components (10-20 นาที)
7. เสร็จ!

### เปิดโปรเจคครั้งแรก:

```
1. ใน Android Studio: File → Open
2. เลือกโฟลเดอร์: C:\Users\warat\Documents\project_t_oak\android_app
3. คลิก OK
4. รอ Gradle sync (ครั้งแรกนานที่สุด 5-10 นาที)
5. เห็นไฟล์โปรเจคด้านซ้าย = สำเร็จ!
```

---

## 📊 Checklist

**ก่อน Build APK:**
- [ ] Android Studio ติดตั้งแล้ว
- [ ] เปิดโปรเจค android_app แล้ว
- [ ] Gradle sync เสร็จแล้ว (ไม่มี error)
- [ ] แก้ Server URL แล้ว (IP ของ PC)
- [ ] Flask Server รันบน PC แล้ว

**ก่อนติดตั้งบนมือถือ:**
- [ ] มือถือและ PC อยู่ WiFi เดียวกัน
- [ ] เปิด USB Debugging (ถ้าใช้ USB)
- [ ] อนุญาต Unknown Sources (ถ้าใช้ APK)

---

## 💡 Tips

1. **Build ครั้งแรกช้าเสมอ** - ครั้งต่อไปเร็วขึ้น
2. **แก้โค้ดแล้วต้อง Build ใหม่** - กดปุ่ม Run หรือ Build APK
3. **ทดสอบบ่อยๆ** - รันบนมือถือจริงดีกว่า Emulator
4. **WiFi เดียวกัน** - สำคัญมาก! ไม่งั้นเชื่อมต่อไม่ได้

---

## 🎉 เสร็จแล้ว!

เมื่อทำทุกขั้นตอนครบ คุณจะได้:

✅ APK ไฟล์ที่ติดตั้งได้
✅ แอพ Android ที่เปิด WebView
✅ เชื่อมต่อกับ Flask Server
✅ ใช้งาน PalmSens ผ่านมือถือได้

**ถามเพิ่มเติม:**
อ่าน `README.md` ในโฟลเดอร์ android_app
