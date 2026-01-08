# 📘 คู่มือการใช้งานโดยละเอียด

## สารบัญ
1. [การติดตั้ง](#การติดตั้ง)
2. [การเตรียมพร้อม](#การเตรียมพร้อม)
3. [การใช้งาน](#การใช้งาน)
4. [การแก้ปัญหา](#การแก้ปัญหา)
5. [คำถามที่พบบ่อย](#คำถามที่พบบ่อย)

---

## การติดตั้ง

### ขั้นตอนที่ 1: ติดตั้ง Python

1. ดาวน์โหลด Python จาก [python.org](https://www.python.org/downloads/)
2. เลือกเวอร์ชัน 3.8 ขึ้นไป
3. ติดตั้ง โดย **เช็ค "Add Python to PATH"** ด้วย
4. ตรวจสอบการติดตั้ง:
   ```powershell
   python --version
   ```

### ขั้นตอนที่ 2: ติดตั้ง .NET Framework

1. สำหรับ Windows: ดาวน์โหลดและติดตั้ง [.NET Framework 4.7.2](https://dotnet.microsoft.com/download/dotnet-framework) ขึ้นไป
2. รีสตาร์ทคอมพิวเตอร์หลังติดตั้ง

### ขั้นตอนที่ 3: ดาวน์โหลด PalmSens SDK (ถ้าต้องการใช้เครื่องจริง)

1. ใช้ Git (แนะนำ):
   ```powershell
   cd C:\
   git clone https://github.com/PalmSens/PalmSens_SDK.git
   ```

2. หรือดาวน์โหลด ZIP:
   - ไปที่ [GitHub - PalmSens SDK](https://github.com/PalmSens/PalmSens_SDK)
   - คลิก "Code" → "Download ZIP"
   - แตกไฟล์ไปที่ `C:\PalmSens_SDK\`

### ขั้นตอนที่ 4: Setup โปรเจค

**แบบอัตโนมัติ (แนะนำ):**
```powershell
cd C:\Users\warat\Documents\project_t_oak
.\setup_new.ps1
```

**แบบ Manual:**

1. สร้าง Virtual Environment:
   ```powershell
   python -m venv venv
   ```

2. เปิดใช้งาน venv:
   ```powershell
   .\venv\Scripts\Activate.ps1
   
   # หากเจอข้อผิดพลาด execution policy ให้รัน:
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```
4. อัพเกรด pip:
   ```powershell
   python -m pip install --upgrade pip
   ```
5. ติดตั้ง packages:
   ```powershell
   pip install -r requirements.txt
   ```

### ขั้นตอนที่ 5: ตั้งค่า Path ของ SDK

1. เปิดไฟล์ `src/palmsens_connector.py`
2. แก้ไขบรรทัดที่ 11:
   ```python
   PALMSENS_SDK_PATH = r"C:\PalmSens_SDK\SDK .NET Standard\SDK"
   ```
   ให้ตรงกับที่คุณวาง SDK ไว้

---

## การเตรียมพร้อม

### การเชื่อมต่อเครื่อง PalmSens

1. **เสียบสาย USB** เชื่อมเครื่อง PalmSens กับคอมพิวเตอร์
2. **ติดตั้ง Driver** (ถ้ายังไม่ได้ติดตั้ง):
   - Windows จะติดตั้งอัตโนมัติในบางกรณี
   - หรือดาวน์โหลด driver จาก [PalmSens Support](https://www.palmsens.com/support/)
3. **ตรวจสอบ COM Port**:
   - เปิด Device Manager (กด Win + X → Device Manager)
   - ดูที่ "Ports (COM & LPT)"
   - จดเลข COM port (เช่น COM3, COM4)

### การเปิด Virtual Environment (ทุกครั้งที่ใช้งาน)

```powershell
# ไปที่โฟลเดอร์โปรเจค
cd C:\Users\warat\Documents\project_t_oak

# เปิด venv
.\venv\Scripts\Activate.ps1

# จะเห็น (venv) ข้างหน้า prompt
```

---

## การใช้งาน

### วิธีที่ 1: ใช้ GUI (แนะนำ)

1. เปิด Virtual Environment
2. รันโปรแกรม:
   ```powershell
   python src/gui.py
   ```
3. **ขั้นตอนการใช้งาน**:
   
   #### 3.1 เชื่อมต่อเครื่อง
   - คลิก "🔍 ค้นหาเครื่อง"
   - เลือกเครื่องที่ต้องการจาก dropdown
   - คลิก "เชื่อมต่อ"
   - รอจนกว่าสถานะจะเป็น "● เชื่อมต่อแล้ว" (สีเขียว)
   
   #### 3.2 ตั้งค่าการวัด
   - เลือกประเภทการวัด: "Chronoamperometry" หรือ "Cyclic Voltammetry"
   - ใส่ค่าพารามิเตอร์:
     - **แรงดัน (V)**: แรงดันที่ต้องการใช้ (เช่น 0.5 V)
     - **ระยะเวลา (s)**: เวลาที่ต้องการวัด (เช่น 10 วินาที)
     - **ช่วงเวลา (s)**: ระยะห่างระหว่างแต่ละจุดข้อมูล (เช่น 0.1 วินาที)
   
   #### 3.3 เริ่มวัดค่า
   - คลิก "▶ เริ่มวัด"
   - รอจนกว่าการวัดจะเสร็จ (progress bar จะหยุด)
   - กราฟจะแสดงผลอัตโนมัติ
   - สถิติจะปรากฏในช่อง "📈 สถิติ"
   
   #### 3.4 บันทึกข้อมูล
   - **บันทึก CSV**: คลิก "💾 บันทึกข้อมูล CSV" → เลือกที่ตำแหน่ง
   - **ส่งออก Excel**: คลิก "📊 ส่งออก Excel" → จะได้ไฟล์ .xlsx พร้อมสถิติ
   - **บันทึกกราฟ**: คลิก "💾 บันทึกกราฟ" → จะได้รูปภาพ PNG
   
   #### 3.5 ปิดการใช้งาน
   - คลิก "ตัดการเชื่อมต่อ" ก่อนปิดโปรแกรม
   - ปิดหน้าต่างโปรแกรม

### วิธีที่ 2: ใช้ Command Line (สำหรับทดสอบ)

#### ทดสอบการเชื่อมต่อ
```powershell
python src/palmsens_connector.py
```
ผลลัพธ์ที่ควรเห็น:
```
🔍 กำลังค้นหาเครื่อง PalmSens...
✅ พบเครื่อง 1 เครื่อง:
  1. EmstatPico - PS12345
🔌 กำลังเชื่อมต่อกับเครื่อง...
✅ เชื่อมต่อสำเร็จ
```

#### ทดสอบการวัดค่า
```powershell
python src/measurement.py
```

#### ทดสอบการประมวลผลข้อมูล
```powershell
python src/data_processor.py
```

---

## การแก้ปัญหา

### ปัญหา 1: pythonnet ติดตั้งไม่ได้

**อาการ**: `pip install pythonnet` ล้มเหลว

**วิธีแก้**:
1. ตรวจสอบว่าติดตั้ง .NET Framework แล้ว
2. อัพเกรด pip:
   ```powershell
   python -m pip install --upgrade pip
   ```
3. ติดตั้งผ่าน wheel:
   ```powershell
   pip install pythonnet --upgrade --no-cache-dir
   ```
4. หากยังไม่ได้ ให้ดาวน์โหลด wheel file จาก [PyPI](https://pypi.org/project/pythonnet/) แล้วติดตั้งแบบ local

### ปัญหา 2: ไม่พบเครื่อง PalmSens

**อาการ**: คลิก "ค้นหาเครื่อง" แล้วไม่พบเครื่อง

**วิธีแก้**:
1. **ตรวจสอบการเชื่อมต่อ**:
   - สาย USB เสียบแน่นหรือไม่
   - เครื่องเปิดอยู่หรือไม่
2. **ตรวจสอบ Driver**:
   - เปิด Device Manager
   - ดูว่ามีอุปกรณ์แสดงใน "Ports (COM & LPT)" หรือไม่
   - ถ้าไม่มี → ติดตั้ง driver จาก PalmSens
3. **ลองเปลี่ยนสาย USB หรือ port USB**
4. **รีสตาร์ทเครื่อง PalmSens**

### ปัญหา 3: SDK ไม่โหลด

**อาการ**: เห็นข้อความ "⚠️ ไม่พบ PalmSens SDK"

**วิธีแก้**:
1. ตรวจสอบว่า SDK อยู่ที่ path ที่ถูกต้อง
2. เปิดไฟล์ `src/palmsens_connector.py`
3. แก้ไขบรรทัด:
   ```python
   PALMSENS_SDK_PATH = r"C:\PalmSens_SDK\SDK .NET Standard\SDK"
   ```
   ให้ตรงกับที่คุณวาง SDK จริง ๆ
4. ตรวจสอบว่าในโฟลเดอร์นั้นมีไฟล์ DLL เช่น:
   - `PalmSens.Core.dll`
   - `PalmSens.Devices.dll`

### ปัญหา 4: Import Error

**อาการ**: `ModuleNotFoundError: No module named 'xxx'`

**วิธีแก้**:
1. ตรวจสอบว่าเปิด Virtual Environment แล้ว (ต้องเห็น `(venv)`)
2. ติดตั้ง dependencies อีกครั้ง:
   ```powershell
   pip install -r requirements.txt
   ```
3. ตรวจสอบว่า Python version ถูกต้อง:
   ```powershell
   python --version
   ```

### ปัญหา 5: GUI ไม่แสดงกราฟ

**อาการ**: กราฟว่างเปล่าหรือไม่แสดง

**วิธีแก้**:
1. ตรวจสอบว่า matplotlib ติดตั้งแล้ว:
   ```powershell
   pip install matplotlib --upgrade
   ```
2. ถ้าใช้ Remote Desktop อาจมีปัญหากับ tkinter → ใช้ VNC แทน
3. ลองคลิก "🔄 รีเฟรชกราฟ"

### ปัญหา 6: Execution Policy (PowerShell)

**อาการ**: ไม่สามารถรัน `Activate.ps1` ได้

**วิธีแก้**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## คำถามที่พบบ่อย

### Q1: ต้องติดตั้งอะไรบ้าง?
**A**: 
1. Python 3.8+
2. .NET Framework 4.7.2+
3. PalmSens SDK
4. Python packages จาก `requirements.txt`
5. Driver ของเครื่อง PalmSens

### Q2: ใช้ได้กับระบบปฏิบัติการอะไรบ้าง?
**A**: 
- **Windows**: รองรับเต็มที่ ✅
- **Mac/Linux**: อาจมีปัญหากับ pythonnet เนื่องจาก .NET ⚠️

### Q3: ข้อมูลที่วัดได้บันทึกที่ไหน?
**A**: 
- ค่า default: โฟลเดอร์ `data/`
- คุณสามารถเลือก path เองได้เวลาบันทึก

### Q4: รองรับเครื่อง PalmSens รุ่นอะไรบ้าง?
**A**: 
- EmstatPico
- PalmSens4
- PSTrace
- และรุ่นอื่น ๆ ที่รองรับโดย PalmSens SDK

### Q5: วัดค่าอะไรได้บ้าง?
**A**: 
ปัจจุบันรองรับ:
- Chronoamperometry
- Cyclic Voltammetry

สามารถเพิ่ม techniques อื่น ๆ ได้ตาม SDK

### Q6: ทำ Calibration ยังไง?
**A**: 
1. เตรียม standard solutions หลายความเข้มข้น
2. วัดค่าแต่ละ concentration
3. พล็อต calibration curve (current vs concentration)
4. หา slope และ intercept
5. ใส่ค่าใน `calculate_concentration()` ในไฟล์ `data_processor.py`

### Q7: ต้องการ real-time plotting ทำได้ไหม?
**A**: 
ได้ แต่ต้องแก้ไขโค้ดเพิ่มเติม:
- ใช้ threading สำหรับอัพเดทกราฟ
- ใช้ animation ของ matplotlib

### Q8: ส่งออกข้อมูลเป็น PDF ได้ไหม?
**A**: 
ได้ โดยติดตั้ง reportlab:
```powershell
pip install reportlab
```
แล้วเพิ่มฟังก์ชันสำหรับสร้าง PDF report

### Q9: ใช้กับ Arduino/Raspberry Pi ได้ไหม?
**A**: 
- Arduino: ไม่ได้ (ต้องใช้ PalmSens devices)
- Raspberry Pi: ได้ ถ้าติดตั้ง Mono (.NET runtime for Linux)

### Q10: มี API สำหรับใช้กับแอพอื่นหรือไม่?
**A**: 
ปัจจุบันยังไม่มี แต่สามารถสร้าง REST API ด้วย FastAPI ได้โดย:
1. Uncomment ใน `requirements.txt`:
   ```
   fastapi>=0.104.0
   uvicorn>=0.24.0
   ```
2. สร้างไฟล์ `api.py` ใหม่
3. ใช้ FastAPI สร้าง endpoints

---

## เอกสารเพิ่มเติม

- [PalmSens Official Documentation](https://www.palmsens.com/knowledgebase-category/software-docs/)
- [PalmSens SDK GitHub](https://github.com/PalmSens/PalmSens_SDK)
- [Python.NET Documentation](https://pythonnet.github.io/)

---

## ติดต่อ & สนับสนุน

หากมีคำถามหรือพบปัญหา:
1. อ่าน documentation นี้อีกครั้ง
2. ตรวจสอบ GitHub Issues
3. ติดต่อ PalmSens Support: support@palmsens.com

---

**เวอร์ชัน**: 1.0.0  
**อัพเดทล่าสุด**: ธันวาคม 2025
