# 🚀 Quick Start Guide

## การเริ่มต้นอย่างรวดเร็ว (5 นาที)

### ขั้นที่ 1: เช็คความพร้อม ✅

```powershell
# เช็ค Python
python --version
# ต้องเป็น 3.8 ขึ้นไป

# เช็ค pip
pip --version
```

### ขั้นที่ 2: ดาวน์โหลด PalmSens SDK

```powershell
cd C:\
git clone https://github.com/PalmSens/PalmSens_SDK.git
```

หรือดาวน์โหลด ZIP จาก: https://github.com/PalmSens/PalmSens_SDK

### ขั้นที่ 3: Setup โปรเจค (อัตโนมัติ)

```powershell
# ไปที่โฟลเดอร์โปรเจค
cd C:\Users\warat\Documents\project_t_oak

# รัน setup script (ทำทุกอย่างอัตโนมัติ)
.\setup_new.ps1
```

หรือ Manual:

```powershell
# สร้าง virtual environment
python -m venv venv

# เปิด venv
.\venv\Scripts\Activate.ps1

# ติดตั้ง packages
pip install -r requirements.txt

# Copy DLL files
Copy-Item "C:\PalmSens_SDK\python\src\pypalmsens\_libpalmsens\win\*.dll" -Destination "lib\palmsens\"
```

### ขั้นที่ 4: เลือก Mode

แก้ไขไฟล์ `.env`:

```env
# ใช้ Mock mode (ทดสอบไม่ต้องมีเครื่อง)
FORCE_MOCK_MODE=true

# หรือใช้เครื่องจริง (ต้องมี SDK + เครื่อง PalmSens)
FORCE_MOCK_MODE=false
```

ให้ตรงกับที่คุณวาง SDK

### ขั้นที่ 5: ทดสอบ

```powershell
# ทดสอบการเชื่อมต่อ
python src/palmsens_connector.py

# รัน GUI
python src/gui.py
```

### ขั้นที่ 6: ใช้งาน

1. คลิก "🔍 ค้นหาเครื่อง"
2. คลิก "เชื่อมต่อ"
3. ใส่ค่าพารามิเตอร์
4. คลิก "▶ เริ่มวัด"
5. บันทึกข้อมูล

---

## Checklist การติดตั้ง

- [ ] Python 3.8+ ติดตั้งแล้ว
- [ ] .NET Framework 4.7.2+ ติดตั้งแล้ว
- [ ] PalmSens SDK ดาวน์โหลดแล้ว
- [ ] Virtual environment สร้างแล้ว
- [ ] Dependencies ติดตั้งแล้ว (`requirements.txt`)
- [ ] Path ของ SDK แก้ไขแล้ว
- [ ] เครื่อง PalmSens เชื่อมต่อแล้ว
- [ ] Driver ติดตั้งแล้ว

---

## คำสั่งที่ใช้บ่อย

```powershell
# เปิด venv
.\venv\Scripts\Activate.ps1

# รัน GUI
python src/gui.py

# ปิด venv
deactivate

# ติดตั้ง package เพิ่ม
pip install <package_name>

# อัพเดท requirements
pip freeze > requirements.txt
```

---

## การแก้ปัญหาเบื้องต้น

### ไม่พบเครื่อง PalmSens
- เช็คสาย USB
- ติดตั้ง driver
- ลอง USB port อื่น

### pythonnet ติดตั้งไม่ได้
- ติดตั้ง .NET Framework
- อัพเกรด pip: `python -m pip install --upgrade pip`

### GUI ไม่เปิด
- เช็คว่าเปิด venv แล้ว
- ติดตั้ง matplotlib: `pip install matplotlib`

---

**ดูคู่มือฉบับเต็มที่**: `docs/MANUAL.md`
