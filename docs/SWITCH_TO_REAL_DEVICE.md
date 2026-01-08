# 🔌 คู่มือการเปลี่ยนจาก Mock Mode ไปใช้อุปกรณ์จริง

## 📋 สรุปสถานะปัจจุบัน

### ✅ สิ่งที่พร้อมแล้ว:
1. ✅ **PalmSens SDK** - ดาวน์โหลดและ copy DLL แล้ว
   - ที่ตั้ง: `C:\PalmSens_SDK`
   - DLL files: `lib\palmsens\` (13 ไฟล์)
   
2. ✅ **โค้ดรองรับ** - มี `palmsens_connector.py` และ `measurement.py` พร้อมใช้งาน

3. ✅ **Mock Mode** - ทำงานได้ดี สำหรับทดสอบ

### ❌ สิ่งที่ยังขาด (เมื่อพร้อมใช้เครื่องจริง):
1. ❌ **PyPalmSens** - ติดตั้งด้วย `pip install pypalmsens` (แนะนำ)
2. ❌ **pythonnet** - ทางเลือกสอง: `pip install pythonnet` (ถ้าไม่ใช้ PyPalmSens)
3. ❌ **Driver อุปกรณ์** - Windows จะติดตั้งอัตโนมัติเมื่อเสียบครั้งแรก

### ✅ โค้ดพร้อมแล้ว - **ไม่ต้องแก้!**
- ✅ **Auto-detection** - ระบบตรวจจับ SDK อัตโนมัติ
- ✅ **Auto-fallback** - ไม่มี SDK ก็ใช้ Mock อัตโนมัติ
- ✅ **Environment control** - ปรับได้ผ่าน `FORCE_MOCK_MODE`

---

## 🚀 วิธีใช้เครื่องจริง (ง่ายมาก!)

### วิธีที่ 1: ติดตั้ง PyPalmSens (แนะนำ) 🎯

**ทำแค่ 3 ขั้นตอน:**

```powershell
# 1. ติดตั้ง PyPalmSens
pip install pypalmsens

# 2. เสียบเครื่อง PalmSens เข้า USB
#    (Driver จะติดตั้งอัตโนมัติ)

# 3. รันแอพตามปกติ
python src\gui.py
# หรือ
cd web ; python app.py
```

**ระบบจะ Auto-detect เครื่องจริงอัตโนมัติ!** ✨

---

### วิธีที่ 2: ใช้ pythonnet + DLL (ทางเลือก)

```powershell
# 1. ติดตั้ง pythonnet
pip install pythonnet

# 2. DLL files อยู่ที่: lib\palmsens\ แล้ว (13 ไฟล์)

# 3. เสียบเครื่อง + รันแอพ
python src\gui.py
```

**ระบบจะตรวจจับ DLL อัตโนมัติ!**

---

### 🎛️ การควบคุม Mode ด้วยตนเอง

**ถ้าต้องการบังคับใช้ Mock Mode:**

แก้ไขไฟล์ `.env`:
```
FORCE_MOCK_MODE=true
```

**กลับไปใช้ Auto-detect:**
```
FORCE_MOCK_MODE=false
```

**ไม่ต้องแก้โค้ดเลย!** โค้ดทำงานอัตโนมัติแล้ว

---

## 📝 Checklist ก่อนเสียบเครื่องจริง (ง่ายมาก!)

**PyPalmSens (แนะนำ):**
- [ ] 1. ติดตั้ง: `pip install pypalmsens`
- [ ] 2. เสียบเครื่อง PalmSens เข้า USB
- [ ] 3. รันแอพ: `python src\gui.py`
- [ ] 4. เสร็จ! ✅

**pythonnet (ทางเลือก):**
- [ ] 1. ติดตั้ง: `pip install pythonnet`
- [ ] 2. ตรวจสอบ DLL อยู่ที่ `lib\palmsens\` (ครบ 13 ไฟล์)
- [ ] 3. เสียบเครื่อง PalmSens เข้า USB
- [ ] 4. รันแอพ: `python src\gui.py`
- [ ] 5. เสร็จ! ✅

**หมายเหตุ:** 
- ❌ **ไม่ต้องแก้โค้ด** - ระบบ Auto-detect แล้ว
- ❌ **ไม่ต้องแก้ .env** - ถ้าต้องการ Auto-detect (default)
- ✅ **แก้ .env** เป็น `FORCE_MOCK_MODE=true` ถ้าต้องการบังคับใช้ Mock เท่านั้น

---

## 🔍 วิธีตรวจสอบว่าระบบทำงาน

**ตรวจสอบ PyPalmSens:**
```powershell
python -c "from pypalmsens import PSDevice; print('✅ PyPalmSens works')"
python -c "from pypalmsens import PSDevice; print(PSDevice.list_devices())"
```

**ตรวจสอบ pythonnet:**
```powershell
python -c "import clr; print('✅ pythonnet works')"
```

**ตรวจสอบว่าแอพใช้ Mode ไหน:**
```powershell
python src\gui.py
```
ดูข้อความแรก:
- `✅ โหลด PyPalmSens สำเร็จ` = ใช้เครื่องจริง
- `✅ โหลด PalmSens .NET SDK สำเร็จ` = ใช้เครื่องจริง (pythonnet)
- `ℹ️ จะใช้ Mock mode แทน` = ใช้ Mock (ไม่มี SDK)

---

## ⚠️ ข้อควรระวัง

1. **PyPalmSens vs .NET Direct**
   - PyPalmSens = wrapper ที่ง่ายกว่า (แนะนำ)
   - .NET Direct = ซับซ้อนกว่า แต่ควบคุมได้ละเอียด

2. **Driver**
   - Windows อาจจำเป็นต้องติดตั้ง WinUSB driver
   - หากไม่ detect ลอง: Zadig tool

3. **การทดสอบ**
   - ทดสอบกับ Mock ก่อนเสมอ
   - แล้วค่อยเปลี่ยนไปใช้เครื่องจริง

---

## 📚 เอกสารอ้างอิง

- PyPalmSens GitHub: https://github.com/PalmSens/PalmSens_SDK/tree/main/python
- PalmSens SDK Docs: https://palmsens.github.io/PalmSens_SDK/
- Pythonnet Docs: https://pythonnet.github.io/

---

## 🎯 สรุป

**ตอนนี้ (Mock Mode):**
- ✅ ข้อมูลจำลอง 100% - ใช้งานได้เลย
- ✅ โค้ดพร้อม Auto-detect แล้ว
- ✅ DLL files พร้อม (13 ไฟล์)

**เมื่อพร้อมใช้เครื่องจริง (ง่ายมาก!):**
1. `pip install pypalmsens` (แนะนำ) หรือ `pip install pythonnet`
2. เสียบเครื่อง PalmSens เข้า USB
3. รันแอพตามปกติ: `python src\gui.py`
4. ✅ **เสร็จ!** - ระบบตรวจจับเครื่องจริงอัตโนมัติ

**ไม่ต้อง:**
- ❌ แก้โค้ด
- ❌ แก้ .env (ถ้าต้องการ Auto-detect)
- ❌ ติดตั้ง driver เอง (Windows ทำอัตโนมัติ)

**หากต้องการบังคับใช้ Mock:**
```
FORCE_MOCK_MODE=true  # ใน .env
```
