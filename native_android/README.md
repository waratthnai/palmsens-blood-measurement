# แอปพลิเคชัน Android สำหรับวัดค่าเลือดด้วยอุปกรณ์ PalmSens

## 📱 ภาพรวม
แอปพลิเคชัน Android แบบ Native ที่ใช้สำหรับเชื่อมต่ออุปกรณ์วัดค่าเลือด PalmSens ผ่าน USB Serial โดยตรง

## ✨ คุณสมบัติ
- ✅ สื่อสาร USB Serial แบบ Native (ไม่ต้องใช้ PC หรือ Termux)
- ✅ เชื่อมต่อโดยตรงกับอุปกรณ์ PalmSens ผ่าน USB OTG
- ✅ รองรับเทคนิคการวัดหลากหลาย:
  - Chronoamperometry (CA)
  - Cyclic Voltammetry (CV)
  - Linear Sweep Voltammetry (LSV)
  - Differential Pulse Voltammetry (DPV)
  - Square Wave Voltammetry (SWV)
- ✅ แสดงกราฟข้อมูลแบบเรียลไทม์ด้วย MPAndroidChart
- ✅ วิเคราะห์ทางสถิติ (ค่าเฉลี่ย, ส่วนเบี่ยงเบนมาตรฐาน, ค่าต่ำสุด, ค่าสูงสุด, มัธยฐาน)
- ✅ ใช้ Material Design 3 UI
- ✅ สถาปัตยกรรมสมัยใหม่ด้วย Jetpack Compose

## 🏗️ สถาปัตยกรรม

### เทคโนโลยีที่ใช้
- **ภาษา:** Kotlin 1.9.20
- **UI Framework:** Jetpack Compose
- **สถาปัตยกรรม:** MVVM (Model-View-ViewModel)
- **USB Communication:** usb-serial-for-android 3.7.3
- **กราฟ:** MPAndroidChart 3.1.0
- **Async:** Kotlin Coroutines & Flow
- **Min SDK:** 24 (Android 7.0)
- **Target SDK:** 34 (Android 14)

### โครงสร้างโปรเจค
```
app/src/main/java/com/palmsens/bloodmeasurement/native/
├── MainActivity.kt                 # Activity หลักพร้อมระบบนำทาง
├── data/
│   ├── DataPoint.kt               # โมเดลข้อมูล
│   ├── DeviceData.kt              # โมเดลอุปกรณ์ USB
│   └── MeasurementData.kt         # พารามิเตอร์การวัด
├── usb/
│   └── UsbSerialManager.kt        # การสื่อสาร USB Serial
├── measurement/
│   └── MeasurementController.kt   # ตรรกะการวัด
├── viewmodel/
│   └── MainViewModel.kt           # Main ViewModel
└── ui/
    ├── screens/
    │   ├── DeviceListScreen.kt    # UI สำหรับค้นหาอุปกรณ์
    │   ├── MeasurementScreen.kt   # ควบคุมการวัด
    │   └── GraphScreen.kt         # แสดงข้อมูลเป็นกราฟ
    └── theme/
        └── Theme.kt               # ธีม Material Design 3
```

## 🚀 วิธีการ Build

### สิ่งที่ต้องมีก่อน
- Android Studio Hedgehog (2023.1.1) หรือใหม่กว่า
- JDK 17
- Android SDK 34
- สายเคเบิล USB OTG
- อุปกรณ์ PalmSens (Sensit/Smart PalmSens BV)

### ขั้นตอนการ Build

1. **เปิดใน Android Studio:**
   ```bash
   cd native_android
   # เปิดโฟลเดอร์ใน Android Studio
   ```

2. **Sync Gradle:**
   - Android Studio จะ sync Gradle โดยอัตโนมัติ
   - รอให้ดาวน์โหลด dependencies เสร็จ

3. **Build APK:**
   ```bash
   # Debug build
   ./gradlew assembleDebug
   
   # Release build
   ./gradlew assembleRelease
   ```

4. **ตำแหน่งไฟล์ที่ได้:**
   - Debug: `app/build/outputs/apk/debug/app-debug.apk`
   - Release: `app/build/outputs/apk/release/app-release.apk`

### ติดตั้ง APK

**วิธีที่ 1: ติดตั้งผ่าน USB**
```bash
adb install app/build/outputs/apk/debug/app-debug.apk
```

**วิธีที่ 2: คัดลอกไฟล์โดยตรง**
1. คัดลอก APK ไปยังหน่วยความจำของโทรศัพท์
2. เปิดแอปจัดการไฟล์บนโทรศัพท์
3. แตะไฟล์ APK
4. อนุญาตการติดตั้งจากแหล่งที่ไม่รู้จัก (ถ้าถูกถาม)
5. ติดตั้ง

## 📖 คู่มือการใช้งาน

### 1. เปิดใช้งานครั้งแรก
1. เชื่อมต่ออุปกรณ์ PalmSens ผ่านสายเคเบิล USB OTG
2. เปิดแอป
3. อนุญาตการเข้าถึง USB เมื่อถูกถาม
4. แตะ "Scan Devices" หากไม่ตรวจจับอัตโนมัติ

### 2. เชื่อมต่อกับอุปกรณ์
1. เลือกอุปกรณ์ PalmSens ของคุณจากรายการ
2. รอการเชื่อมต่อ (เครื่องหมายถูกสีเขียว)
3. จะนำทางไปยังหน้าจอการวัดโดยอัตโนมัติ

### 3. เริ่มการวัด
1. เลือกเทคนิคการวัด (ค่าเริ่มต้น: Chronoamperometry)
2. ปรับพารามิเตอร์:
   - **CA:** ศักย์ไฟฟ้า, ระยะเวลา, ช่วงเวลา
   - **CV:** ศักย์ไฟฟ้าเริ่มต้น, จุดสุดยอด, อัตราการสแกน, จำนวนรอบ
3. แตะ "Start Measurement"
4. ดูความคืบหน้าแบบเรียลไทม์
5. แตะ "View Graph" เมื่อเสร็จสิ้น

### 4. ดูผลลัพธ์
- **กราฟ:** แผนภูมิแบบโต้ตอบพร้อมซูมและแพน
- **สถิติ:** ค่าเฉลี่ย, ส่วนเบี่ยงเบนมาตรฐาน, ค่าต่ำสุด, ค่าสูงสุด, มัธยฐาน
- **ส่งออก:** (TODO) บันทึกข้อมูลเป็น CSV/JSON

## 🔧 สถาปัตยกรรมโค้ด

### การไหลของข้อมูล
```
อุปกรณ์ USB
    ↓
UsbSerialManager (Serial I/O)
    ↓
MeasurementController (โปรโตคอล)
    ↓
MainViewModel (จัดการสถานะ)
    ↓
UI Screens (Jetpack Compose)
```

### คอมโพเนนต์หลัก

#### UsbSerialManager
แปลงมาจาก Python `src/palmsens_connector.py`:
- ค้นหาอุปกรณ์
- เชื่อมต่อ Serial (115200 baud)
- ส่งคำสั่ง
- อ่านข้อมูล

#### MeasurementController
แปลงมาจาก Python `src/measurement.py`:
- ดำเนินการวัด
- เก็บข้อมูลแบบเรียลไทม์
- จัดการโปรโตคอล
- ติดตามความคืบหน้า

#### MainViewModel
- จัดการสถานะส่วนกลาง
- UI state flow
- อัปเดตพารามิเตอร์
- ตรรกะการนำทาง

## 📡 โปรโตคอล PalmSens

### รูปแบบคำสั่ง
```
MEASURE:CA,potential,duration\n
MEASURE:CV,start,v1,v2,scanRate,cycles\n
STOP\n
```

### รูปแบบการตอบกลับ
**JSON:**
```json
{"time": 0.5, "current": 1.23e-6, "potential": 0.5}
```

**CSV:**
```
0.5,1.23e-6
0.6,1.45e-6
```

## 🐛 การแก้ไขปัญหา

### ไม่พบอุปกรณ์
- ตรวจสอบสายเคเบิล USB OTG
- ตรวจสอบว่าอุปกรณ์เปิดอยู่
- สแกนอุปกรณ์ใหม่
- ตรวจสอบสิทธิ์ USB ในการตั้งค่า Android

### การเชื่อมต่อล้มเหลว
- ถอดปลั๊กและเสียบอุปกรณ์ใหม่
- รีสตาร์ทแอป
- ตรวจสอบว่าอุปกรณ์ไม่ได้ถูกใช้งานโดยแอปอื่น
- ตรวจสอบ vendor/product ID ใน `device_filter.xml`

### ไม่ได้รับอนุญาต
- ไปที่ การตั้งค่า → แอป → PalmSens → สิทธิ์
- เปิดใช้งานสิทธิ์การเข้าถึงที่เก็บข้อมูล (สำหรับส่งออกข้อมูล)
- เสียบอุปกรณ์ USB ใหม่เพื่อแสดงกล่องโต้ตอบขออนุญาต

### ไม่ได้รับข้อมูล
- ตรวจสอบว่าอุปกรณ์ตอบสนอง (ตัวบ่งชี้ LED)
- ตรวจสอบ baudrate (115200 เป็นมาตรฐาน)
- ลองใช้พารามิเตอร์การวัดอื่น
- ตรวจสอบเอกสารโปรโตคอลของอุปกรณ์

## 📦 Dependencies

```gradle
// Core
androidx.core:core-ktx:1.12.0
androidx.lifecycle:lifecycle-runtime-ktx:2.7.0

// Compose
androidx.compose:compose-bom:2023.10.01
androidx.compose.material3:material3

// USB Serial
usb-serial-for-android:3.7.3

// Charts
MPAndroidChart:v3.1.0

// Coroutines
kotlinx-coroutines-android:1.7.3
```

## 🆚 เปรียบเทียบกับเวอร์ชัน WebView

| ฟีเจอร์ | แอป WebView | แอป Native |
|---------|-------------|------------|
| การติดตั้ง | APK + Termux/PC | APK เท่านั้น |
| ความซับซ้อน | สูง | ต่ำ |
| ประสิทธิภาพ | ปานกลาง | เร็ว |
| แบตเตอรี่ | ใช้มาก | เหมาะสม |
| ออฟไลน์ | ต้องการเซิร์ฟเวอร์ | ทำงานออฟไลน์ได้เต็มรูปแบบ |
| Play Store | ยาก | ง่าย |
| ประสบการณ์ผู้ใช้ | ซับซ้อน | เรียบง่าย |

## 🔮 การพัฒนาในอนาคต

- [ ] ส่งออกข้อมูลเป็น CSV/JSON
- [ ] แชร์ผลการวัด
- [ ] บันทึกประวัติการวัด
- [ ] ผสานการสำรองข้อมูลบนคลาวด์
- [ ] รองรับอุปกรณ์หลายเครื่อง
- [ ] โปรโตคอลการวัดแบบกำหนดเอง
- [ ] รองรับอุปกรณ์ Bluetooth
- [ ] ธีมโหมดมืด

## 📄 สิทธิ์การใช้งาน

Copyright © 2025 PalmSens Blood Measurement Project

## 👨‍💻 การพัฒนา

แปลงมาจาก codebase Python:
- `src/palmsens_connector.py` → `UsbSerialManager.kt`
- `src/measurement.py` → `MeasurementController.kt`
- `web/app.py` routes → Compose UI screens

**100% Kotlin, 0% Python dependencies** ✨
