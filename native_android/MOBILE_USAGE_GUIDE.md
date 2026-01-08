# 📱 วิธีใช้ Native Android App กับอุปกรณ์ PalmSens

## 🎯 ภาพรวม
แอพ Android นี้รองรับการเชื่อมต่อ PalmSens โดยตรงผ่าน **USB OTG** ไม่ต้องพึ่ง PC!

---

## 📋 สิ่งที่ต้องเตรียม

### 1. โทรศัพท์ Android
- Android 7.0+ (API 24+)
- รองรับ USB OTG (โทรศัพท์ส่วนใหญ่รองรับ)

### 2. USB OTG Cable/Adapter 
**สำคัญมาก!** ต้องมี USB OTG Adapter เพื่อเชื่อมต่ออุปกรณ์:

- **USB-C to USB-A** (ถ้าโทรศัพท์ใช้ USB-C)
- **Micro USB to USB-A** (ถ้าโทรศัพท์ใช้ Micro USB)

ราคาประมาณ 50-200 บาท ซื้อได้ตามร้านคอมพิวเตอร์

### 3. อุปกรณ์ PalmSens
- EmStat Pico หรือรุ่นอื่นๆ ที่รองรับ USB Serial

---

## 🚀 ขั้นตอนการติดตั้ง

### วิธีที่ 1: Build จาก Source Code (แนะนำ)

#### A. เปิด USB Debugging บนโทรศัพท์

1. ไปที่ **Settings** → **About Phone**
2. แตะ **Build Number** 7 ครั้ง (เปิด Developer Mode)
3. กลับไปที่ **Settings** → **Developer Options**
4. เปิด **USB Debugging**

#### B. ติดตั้ง Android Studio (ถ้ายังไม่มี)

ดาวน์โหลด: https://developer.android.com/studio

#### C. เปิดโปรเจคใน Android Studio

```
1. เปิด Android Studio
2. File → Open
3. เลือกโฟลเดอร์: C:\Users\warat\Documents\project_t_oak\native_android
4. รอ Gradle sync เสร็จ (5-10 นาที)
```

#### D. Build และติดตั้ง

**วิธีที่ 1 - ใช้ Android Studio:**
1. เสียบโทรศัพท์เข้า PC (USB)
2. เลือกโทรศัพท์จาก device dropdown
3. กดปุ่ม Run (▶️)

**วิธีที่ 2 - ใช้ Command Line:**

```powershell
# ไปที่โฟลเดอร์ native_android
cd C:\Users\warat\Documents\project_t_oak\native_android

# เชื่อมโทรศัพท์กับ PC
adb devices

# Build และติดตั้ง
.\gradlew.bat installDebug

# APK จะติดตั้งบนโทรศัพท์อัตโนมัติ
```

---

### วิธีที่ 2: ติดตั้ง APK สำเร็จรูป (ถ้ามี)

ถ้ามี APK สำเร็จรูปอยู่แล้ว:

```powershell
# ติดตั้งผ่าน ADB
adb install app-debug.apk

# หรือคัดลอก APK ไปยังโทรศัพท์แล้วติดตั้งเอง
```

---

## 📱 วิธีใช้งาน

### ขั้นตอนที่ 1: เชื่อมต่ออุปกรณ์

1. **เสียบ USB OTG Adapter** เข้ากับโทรศัพท์
2. **เสียบ PalmSens** เข้ากับ USB OTG Adapter
3. **เปิดแอพ** PalmSens Blood Measurement

📱 โทรศัพท์จะขอสิทธิ์ USB:
```
Allow access to the USB device?
[✓] Use by default for this USB device
[Cancel] [OK]
```
กด **OK**

### ขั้นตอนที่ 2: ค้นหาและเชื่อมต่อ

1. แอพจะแสดงหน้า **Device List**
2. กดปุ่ม **"Scan Devices"** (🔄)
3. จะเห็นอุปกรณ์ PalmSens ในรายการ:
   ```
   FTDI USB Serial Device
   VID:0x403 PID:0x6015
   Port: /dev/ttyUSB0
   ```
4. กดที่อุปกรณ์เพื่อ **เชื่อมต่อ**

### ขั้นตอนที่ 3: ทำการวัด

1. เลือก **Technique** (เช่น Chronoamperometry)
2. ตั้งค่าพารามิเตอร์:
   - Potential (V)
   - Duration (s)
   - Interval (s)
3. กดปุ่ม **"Start Measurement"**
4. รอการวัดเสร็จ
5. ดูกราฟและสถิติ

### ขั้นตอนที่ 4: ดูผลลัพธ์

- **กราฟ Real-time**: แสดงขณะวัด
- **สถิติ**: Mean, Std Dev, Min, Max
- **ส่งออกข้อมูล**: บันทึกเป็น CSV

---

## 🔧 Troubleshooting

### ปัญหา: ไม่เห็นอุปกรณ์ในรายการ

**วิธีแก้:**
1. ตรวจสอบ USB OTG Adapter ใช้งานได้
2. ลองถอดและเสียบใหม่
3. ปิด-เปิดแอพใหม่
4. ตรวจสอบว่าโทรศัพท์รองรับ USB OTG:
   ```
   - ลองเสียบ USB Flash Drive ดู
   - ถ้าเห็นไฟล์ = รองรับ USB OTG
   ```

### ปัญหา: USB Permission Denied

**วิธีแก้:**
1. ปิดแอพ
2. ไปที่ Settings → Apps → PalmSens App
3. Clear Data
4. เปิดแอพใหม่
5. อนุญาต USB Permission อีกครั้ง

### ปัญหา: Connection Failed

**วิธีแก้:**
1. ตรวจสอบสาย USB ไม่ชำรุด
2. PalmSens เปิดเครื่องอยู่
3. ลองเชื่อมต่อกับ PC ก่อนเพื่อทดสอบว่าอุปกรณ์ทำงาน

---

## 🆚 เปรียบเทียบ: Native App vs Web App

| คุณสมบัติ | Native App | Web App |
|----------|-----------|---------|
| เสียบ USB โดยตรง | ✅ ใช่ (USB OTG) | ❌ ต้องผ่าน PC |
| ต้องการ PC | ❌ ไม่ต้อง | ✅ ต้องรัน Server |
| ต้องการ WiFi | ❌ ไม่ต้อง | ✅ ต้องเชื่อม |
| Performance | ⚡ เร็วมาก | 🐢 ขึ้นกับเน็ต |
| Real-time | ✅ สมบูรณ์ | ⚠️ มี delay |
| UI | 🎨 Native | 🌐 Web-based |
| ติดตั้ง | 📦 APK | 🌐 Browser |

**สรุป: Native App ดีกว่าถ้าต้องการใช้งานบนโทรศัพท์จริงๆ!**

---

## 📸 ตัวอย่าง Flow การใช้งาน

```
1. เสียบ USB OTG + PalmSens เข้าโทรศัพท์
   ↓
2. เปิดแอพ → ขอ USB Permission → อนุญาต
   ↓
3. หน้า Device List → กด "Scan Devices"
   ↓
4. เห็นอุปกรณ์ → กดเชื่อมต่อ
   ↓
5. หน้า Measurement → เลือก Technique
   ↓
6. ตั้งค่าพารามิเตอร์ → "Start Measurement"
   ↓
7. ดูกราฟ Real-time → รอเสร็จ
   ↓
8. ดูสถิติและส่งออกข้อมูล
```

---

## 🎯 ข้อดีของการใช้บนโทรศัพท์

- ✅ **พกพาง่าย** - ไม่ต้องพกโน้ตบุ๊ค
- ✅ **ใช้งานได้ทันที** - ไม่ต้องเปิด PC
- ✅ **ประหยัดพลังงาน** - ใช้แบตโทรศัพท์
- ✅ **เสถียร** - ไม่ขึ้นกับ WiFi
- ✅ **เร็ว** - ไม่มี network delay

---

## 🛠️ ทางเลือกอื่น: ใช้ Emulator (สำหรับทดสอบ)

ถ้ายังไม่มี USB OTG ให้ลองใช้ Emulator ทดสอบ UI ก่อน:

```powershell
cd native_android
.\run_emulator.ps1
```

**หมายเหตุ:** Emulator ไม่รองรับ USB passthrough ดังนั้นไม่สามารถเชื่อมต่อ PalmSens จริงได้

---

## 📞 ติดปัญหา?

1. ดู log จาก Android Studio Logcat
2. ตรวจสอบ USB OTG Adapter ทำงานได้
3. ทดสอบ PalmSens กับ PC ก่อน

ถ้ายังติดอยู่ แจ้งผมได้เลยครับ!
