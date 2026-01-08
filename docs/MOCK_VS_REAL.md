# วิธีสลับระหว่าง Mock และ Real Device

## 🎯 ระบบ Auto-Detection

แอพจะตรวจสอบอัตโนมัติ:

1. **ตรวจหา pythonnet หรือ pypalmsens**
   - ถ้ามี → พยายามใช้เครื่องจริง
   - ถ้าไม่มี → ใช้ Mock

2. **ตรวจหาอุปกรณ์**
   - ถ้าเจอเครื่อง PalmSens → ใช้เครื่องจริง
   - ถ้าไม่เจอ → กลับมาใช้ Mock

## 🔧 วิธีสลับ Mode

### วิธีที่ 1: บังคับใช้ Mock (แนะนำสำหรับทดสอบ)

แก้ไขไฟล์ `.env`:

```env
FORCE_MOCK_MODE=true
```

จากนั้นรีสตาร์ทแอพ

### วิธีที่ 2: ใช้ Environment Variable

**Windows PowerShell:**
```powershell
$env:FORCE_MOCK_MODE="true"
python src\gui.py
```

**หรือสำหรับ Web App:**
```powershell
$env:FORCE_MOCK_MODE="true"
cd web
python app.py
```

### วิธีที่ 3: ใช้ Auto-detect (Default)

แก้ไขไฟล์ `.env`:

```env
FORCE_MOCK_MODE=false
```

ระบบจะ:
- ลองหา pythonnet/pypalmsens
- ลองเชื่อมต่อเครื่องจริง
- ถ้าไม่ได้ → ใช้ Mock อัตโนมัติ

## 📊 สถานะปัจจุบัน

เมื่อรันแอพ จะแสดงสถานะ:

```
✅ ใช้ Mock mode - สามารถทดสอบได้โดยไม่ต้องมีเครื่อง PalmSens
   (ถ้าต้องการใช้ Mock ให้ตั้ง FORCE_MOCK_MODE=true)
```

หรือ

```
✅ โหลด PalmSens modules สำเร็จ - พร้อมใช้เครื่องจริง
   (ถ้าต้องการใช้ Mock ให้ตั้ง FORCE_MOCK_MODE=true)
```

## 🎨 ตัวอย่างการใช้งาน

### Scenario 1: พัฒนาและทดสอบ (ไม่มีเครื่อง)
```env
FORCE_MOCK_MODE=true
```
→ ใช้ Mock เสมอ

### Scenario 2: ใช้งานจริง (มีเครื่อง)
```env
FORCE_MOCK_MODE=false
```
+ ติดตั้ง: `pip install pypalmsens`
+ เสียบเครื่อง PalmSens
→ ใช้เครื่องจริง

### Scenario 3: ทดสอบบนเครื่องที่มี SDK แต่ไม่อยากใช้
```env
FORCE_MOCK_MODE=true
```
→ บังคับใช้ Mock แม้จะมี SDK

## ⚙️ สรุป

| สถานการณ์ | FORCE_MOCK_MODE | ผลลัพธ์ |
|-----------|----------------|---------|
| ไม่มี SDK | (ค่าใดก็ได้) | Mock |
| มี SDK + ไม่มีเครื่อง | false | Mock (auto-fallback) |
| มี SDK + มีเครื่อง | false | Real Device |
| มี SDK + มีเครื่อง | true | Mock (บังคับ) |

**ข้อดี:** ยืดหยุ่น สลับได้ง่าย ไม่ต้องแก้โค้ด! 🎉
