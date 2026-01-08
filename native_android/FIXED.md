# ✅ แก้ไข Error แล้ว!

## ปัญหาที่พบ:
```
Package 'com.palmsens.bloodmeasurement.native.test' is not a valid Java package name 
as 'native' is a Java keyword
```

## ✅ แก้ไขแล้ว:
- เปลี่ยน package name จาก `.native` → `.app`
- ย้ายโฟลเดอร์ `native/` → `app/`
- อัปเดต imports ทั้งหมด

## 🚀 ตอนนี้ Build ได้แล้ว!

### ขั้นตอนใน Android Studio:

1. **Sync Project:**
   - File → Sync Project with Gradle Files
   - หรือคลิกไอคอน "Sync" ที่ด้านบน

2. **Clean Project:**
   - Build → Clean Project
   - รอให้เสร็จ

3. **Rebuild:**
   - Build → Rebuild Project
   - รอ 2-5 นาที

4. **Build APK:**
   - Build → Build Bundle(s) / APK(s) → Build APK(s)
   - รอจนเห็น "BUILD SUCCESSFUL"

5. **Locate APK:**
   - คลิก "locate" ใน notification
   - หรือไปที่: `app\build\outputs\apk\debug\app-debug.apk`

---

## 📦 Package Name ใหม่:
```
com.palmsens.bloodmeasurement.app
```

## 📁 Structure ใหม่:
```
app/src/main/java/com/palmsens/bloodmeasurement/app/
├── MainActivity.kt
├── data/
├── usb/
├── measurement/
├── viewmodel/
└── ui/
```

---

## ✅ พร้อม Build!

**ใน Android Studio:**
- File → Sync Project with Gradle Files
- Build → Build APK(s)

**ควรได้ APK สำเร็จแล้ว!** 🎉
