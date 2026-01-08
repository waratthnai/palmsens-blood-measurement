# Changelog

## [2.0.0] - 2025-12-08

### ✨ Added - Modern Mobile UI

#### 🎨 UI/UX Improvements
- **Bottom Navigation** - 4 หน้าหลัก (เชื่อมต่อ, การวัด, กราฟ, ข้อมูล)
- **Custom Dropdown** - เลือกเทคนิคแบบสวยงาม พร้อม icon และคำอธิบาย
- **Toast Notifications** - แจ้งเตือนแบบ modern (Success, Error, Warning, Info)
- **Auto Navigation** - เชื่อมต่อสำเร็จ → ย้ายไปหน้าการวัดอัตโนมัติ
- **Gradient & Animations** - Smooth fade, slide, float, pulse effects

#### 📱 Android App Features
- **Top Bar** - Fixed header พร้อม status badge
- **Content Area** - Scrollable content with safe area support
- **Cards** - Modern card design with shadows
- **Stats Preview** - แสดงผลลัพธ์เบื้องต้นหลังวัดค่า
- **History List** - ประวัติการวัด 10 ครั้งล่าสุด (LocalStorage)

#### 🔧 Developer Tools
- **PowerShell Scripts** - Build + Install workflow ไม่ต้องเปิด Android Studio
  - `build_apk.ps1` - Build APK
  - `install_apk.ps1` - Install to emulator
  - `build_and_install.ps1` - One-command workflow
  - `run_emulator.ps1` - Launch emulator

#### 📊 UI Components
- Custom select dropdown with icons and subtitles
- Responsive grid layout (2-4 columns)
- Full-screen chart view (400-600px height)
- Loading overlay with spinner
- Button variants (Primary, Secondary, Success, Danger)
- Form controls with focus states

### 🐛 Fixed
- Android app crash - เปลี่ยน Theme จาก Material เป็น AppCompat
- Deprecated API - ลบ `setAppCacheEnabled()` ออก
- Gradle configuration - ลบ `allprojects{}` สำหรับ Gradle 8.2+
- Namespace conflict - ย้าย package จาก AndroidManifest ไป build.gradle

### 🔄 Changed
- **Theme:** `android:Theme.Material` → `Theme.AppCompat.Light.NoActionBar`
- **Navigation:** Alert-based → Modern toast notifications
- **Dropdown:** Native select → Custom card-based dropdown
- **Layout:** Single page → 4-page navigation system
- **URL:** Emulator default = `http://10.0.2.2:5000`

### 📝 Documentation
- อัพเดท README.md ทั้งหมด
- เพิ่ม troubleshooting guides
- เพิ่มตาราง 11 เทคนิคการวัด
- อัพเดท screenshots และ workflow

---

## [1.0.0] - 2025-12-07

### 🎉 Initial Release

#### Features
- เชื่อมต่อกับ PalmSens SDK
- รองรับ 11 เทคนิคการวัด
- Mock mode สำหรับทดสอบ
- Web interface พื้นฐาน
- Flask REST API
- Data export (Excel)
- Real-time chart (Chart.js)
- Basic Android WebView app

#### Components
- `src/palmsens_connector.py` - PalmSens SDK connector
- `src/measurement.py` - Measurement logic
- `src/data_processor.py` - Data processing
- `web/app.py` - Flask server
- `android_app/` - Android WebView app

---

## Version History

- **2.0.0** (2025-12-08) - Modern Mobile UI
- **1.0.0** (2025-12-07) - Initial Release
