# 🎯 สรุปโครงการ: แอพวัดค่าในเลือดด้วย PalmSens

## 📌 ภาพรวมโครงการ

นี่คือแอพพลิเคชันสำหรับวัดค่าในเลือดโดยใช้เครื่อง **PalmSens** และภาษา **Python** พร้อม GUI ที่ใช้งานง่าย

### เทคโนโลยีที่ใช้
- **ภาษา**: Python 3.8+
- **PalmSens SDK**: .NET SDK ผ่าน pythonnet
- **GUI**: tkinter (มากับ Python)
- **การประมวลผล**: numpy, pandas, matplotlib
- **บันทึกข้อมูล**: CSV, Excel (openpyxl)

---

## 📁 โครงสร้างโปรเจค

```
project_t_oak/
│
├── src/                          # โค้ดหลัก
│   ├── __init__.py              # Package initialization
│   ├── palmsens_connector.py   # เชื่อมต่อกับเครื่อง PalmSens
│   ├── measurement.py           # ระบบวัดค่า
│   ├── data_processor.py        # ประมวลผลข้อมูล
│   └── gui.py                   # หน้าต่าง GUI
│
├── docs/                         # เอกสาร
│   ├── MANUAL.md                # คู่มือฉบับเต็ม
│   ├── QUICKSTART.md            # เริ่มต้นอย่างรวดเร็ว
│   ├── EXAMPLES.md              # ตัวอย่างโค้ด
│   ├── CHECKLIST.md             # รายการตรวจสอบ
│   └── SUMMARY.md               # ไฟล์นี้
│
├── data/                         # ข้อมูลที่วัดได้
│   └── (CSV, Excel, กราฟ)
│
├── tests/                        # ไฟล์ทดสอบ
│
├── venv/                         # Virtual environment
│
├── requirements.txt              # Python packages
├── .env.example                 # ตัวอย่าง config
├── .gitignore                   # Git ignore rules
├── README.md                    # README หลัก
├── setup.ps1                    # Script ติดตั้ง
└── check_system.ps1             # Script ตรวจสอบระบบ
```

---

## 🔧 ฟีเจอร์หลัก

### 1. การเชื่อมต่อ (`palmsens_connector.py`)
✅ ค้นหาเครื่อง PalmSens อัตโนมัติ  
✅ เชื่อมต่อ/ตัดการเชื่อมต่อ  
✅ แสดงข้อมูลเครื่อง (Serial, Firmware)  
✅ จัดการ error ทุกขั้นตอน  
✅ **Auto-detect SDK** - ใช้ PyPalmSens หรือ .NET  
✅ **Mock Mode** - ทดสอบโดยไม่ต้องมีเครื่อง  
✅ **Auto-fallback** - กลับมาใช้ Mock ถ้า SDK ไม่มี  

**ฟังก์ชันหลัก**:
- `discover_devices()` - ค้นหาเครื่อง
- `connect(device_index)` - เชื่อมต่อ
- `disconnect()` - ตัดการเชื่อมต่อ
- `get_device_info()` - ดูข้อมูลเครื่อง

### 2. การวัดค่า (`measurement.py`)
✅ **11 เทคนิคการวัด:**
- Chronoamperometry (CA)
- Cyclic Voltammetry (CV)
- Linear Sweep Voltammetry (LSV)
- Differential Pulse Voltammetry (DPV)
- Square Wave Voltammetry (SWV)
- Normal Pulse Voltammetry (NPV)
- AC Voltammetry (ACV)
- Potentiometry (POT)
- Open Circuit Potentiometry (OCP)
- Fast Amperometry (FAM)
- Impedance Spectroscopy (EIS)

✅ รับข้อมูล real-time  
✅ บันทึกข้อมูลอัตโนมัติ  
✅ **Mock Mode** - ทดสอบไม่ต้องมีเครื่อง

**ฟังก์ชันหลัก**:
- `setup_chronoamperometry()` - ตั้งค่า CA
- `setup_cyclic_voltammetry()` - ตั้งค่า CV
- `setup_linear_sweep_voltammetry()` - ตั้งค่า LSV
- และอื่นๆ อีก 8 เทคนิค
- `run_measurement()` - เริ่มวัด
- `save_data()` - บันทึกข้อมูล

### 3. การประมวลผล (`data_processor.py`)
✅ คำนวณสถิติ (mean, std, min, max, median)  
✅ ทำให้ข้อมูลเรียบ (smoothing)  
✅ ตรวจจับ peaks  
✅ คำนวณความเข้มข้นจาก calibration  
✅ พล็อตกราฟ  
✅ ส่งออก Excel พร้อมสถิติ  

**ฟังก์ชันหลัก**:
- `load_from_measurement()` / `load_from_file()` - โหลดข้อมูล
- `calculate_statistics()` - คำนวณสถิติ
- `smooth_data()` - ทำให้เรียบ
- `detect_peaks()` - หา peaks
- `calculate_concentration()` - คำนวณความเข้มข้น
- `plot_data()` - วาดกราฟ
- `export_to_excel()` - ส่งออก Excel

### 4. GUI (`gui.py`)
✅ ค้นหาและเชื่อมต่อเครื่อง  
✅ ตั้งค่าพารามิเตอร์การวัด  
✅ วัดค่าด้วยปุ่มเดียว  
✅ แสดงกราฟ real-time  
✅ แสดงสถิติข้อมูล  
✅ บันทึก CSV/Excel/กราฟ  
✅ โหลดข้อมูลเก่ามาดูได้  

**หน้าจอหลัก**:
- แผงซ้าย: ควบคุมการเชื่อมต่อ, วัดค่า, จัดการข้อมูล
- แผงขวา: แสดงกราฟและเครื่องมือ

---

## ⚙️ การติดตั้งและใช้งาน

### ขั้นตอนที่ 1: ติดตั้งพื้นฐาน
```powershell
# 1. ติดตั้ง Python 3.8+ จาก python.org
# 2. ติดตั้ง .NET Framework 4.7.2+
# 3. ดาวน์โหลด PalmSens SDK
git clone https://github.com/PalmSens/PalmSens_SDK.git C:\PalmSens_SDK
```

### ขั้นตอนที่ 2: Setup โปรเจค
```powershell
# ไปที่โฟลเดอร์โปรเจค
cd C:\Users\warat\Documents\project_t_oak

# รัน setup script
.\setup.ps1
```

### ขั้นตอนที่ 3: ตรวจสอบระบบ
```powershell
# ตรวจสอบความพร้อม
.\check_system.ps1
```

### ขั้นตอนที่ 4: รันโปรแกรม
```powershell
# เปิด virtual environment
.\venv\Scripts\Activate.ps1

# รัน GUI
python src/gui.py
```

---

## 📖 วิธีใช้งานแบบย่อ

### 1. เปิดโปรแกรม
```powershell
.\venv\Scripts\Activate.ps1
python src/gui.py
```

### 2. เชื่อมต่อเครื่อง
1. คลิก "🔍 ค้นหาเครื่อง"
2. เลือกเครื่องจาก dropdown
3. คลิก "เชื่อมต่อ"

### 3. ตั้งค่าการวัด
- เลือกประเภท: Chronoamperometry
- แรงดัน: 0.5 V (ตัวอย่าง)
- ระยะเวลา: 10 s
- ช่วงเวลา: 0.1 s

### 4. วัดค่า
1. ใส่ตัวอย่าง
2. คลิก "▶ เริ่มวัด"
3. รอจนเสร็จ
4. ดูกราฟและสถิติ

### 5. บันทึก
- คลิก "💾 บันทึกข้อมูล CSV"
- หรือ "📊 ส่งออก Excel"
- หรือ "💾 บันทึกกราฟ"

---

## 🧪 ตัวอย่างการใช้งาน (Code)

### ตัวอย่างที่ 1: เชื่อมต่อและวัดค่า
```python
from palmsens_connector import PalmSensConnector
from measurement import MeasurementController

# เชื่อมต่อ
connector = PalmSensConnector()
connector.discover_devices()
connector.connect(0)

# วัดค่า
controller = MeasurementController(connector)
method = controller.setup_chronoamperometry(
    potential=0.5, duration=10.0, interval=0.1
)
controller.run_measurement(method)

# บันทึก
controller.save_data("data/result.csv")
connector.disconnect()
```

### ตัวอย่างที่ 2: วิเคราะห์ข้อมูล
```python
from data_processor import DataProcessor

processor = DataProcessor()
processor.load_from_file("data/result.csv")

# สถิติ
stats = processor.calculate_statistics()
print(f"ค่าเฉลี่ย: {stats['mean']:.6e} A")

# ความเข้มข้น
conc = processor.calculate_concentration(
    stats['mean'], 
    calibration_slope=1e6,
    calibration_intercept=0.0
)
print(f"ความเข้มข้น: {conc:.2f}")

# ส่งออก
processor.export_to_excel("data/analysis.xlsx")
processor.plot_data(save_filename="data/plot.png")
```

---

## 🔍 การแก้ปัญหา

| ปัญหา | วิธีแก้ |
|-------|---------|
| ไม่พบเครื่อง PalmSens | - ตรวจสอบสาย USB<br>- ติดตั้ง driver<br>- ดู Device Manager |
| pythonnet ติดตั้งไม่ได้ | - ติดตั้ง .NET Framework<br>- อัพเกรด pip |
| SDK ไม่โหลด | - ตรวจสอบ path ใน `palmsens_connector.py`<br>- ตรวจสอบมีไฟล์ DLL |
| Import Error | - เปิด virtual environment<br>- `pip install -r requirements.txt` |

ดูเพิ่มเติมที่: `docs/MANUAL.md`

---

## 📊 Output Files

### CSV (ข้อมูลดิบ)
```
Time (s),Current (A),Timestamp
0.0,1.234567e-06,2024-12-08 12:00:00
0.1,1.235678e-06,2024-12-08 12:00:00
...
```

### Excel (รายงานเต็ม)
- **Sheet 1**: Raw Data
- **Sheet 2**: Statistics
- **Sheet 3**: Processed Data (ถ้ามี)

### PNG (กราฟ)
- กราฟแกน X: เวลา (วินาที)
- กราฟแกน Y: กระแส (A)

---

## 🎓 เอกสารประกอบ

| เอกสาร | คำอธิบาย |
|--------|----------|
| `README.md` | ภาพรวมโปรเจค |
| `docs/QUICKSTART.md` | เริ่มต้นใช้งาน 5 นาที |
| `docs/MANUAL.md` | คู่มือฉบับเต็ม |
| `docs/EXAMPLES.md` | ตัวอย่างโค้ดทั้งหมด |
| `docs/CHECKLIST.md` | รายการตรวจสอบ |
| `docs/SUMMARY.md` | เอกสารนี้ |

---

## 🚀 การพัฒนาต่อยอด

### ฟีเจอร์ที่อาจเพิ่มในอนาคต
- [ ] REST API ด้วย FastAPI
- [ ] Database สำหรับเก็บข้อมูลผู้ป่วย
- [ ] Real-time plotting
- [ ] Auto-calibration
- [ ] Export รายงานเป็น PDF
- [ ] Multi-language support
- [ ] Cloud backup
- [ ] Mobile app integration

### วิธีเพิ่มฟีเจอร์
1. แก้ไขโค้ดที่เกี่ยวข้อง
2. เพิ่ม dependencies ใน `requirements.txt`
3. Update documentation
4. ทดสอบ

---

## 📝 License & Credits

- **PalmSens SDK**: จาก PalmSens BV
- **Python**: PSF License
- **pythonnet**: MIT License
- **matplotlib, numpy, pandas**: BSD License

---

## 💡 Tips & Best Practices

1. **ทำ Calibration เป็นประจำ** - ใช้ standard solutions
2. **วัดซ้ำ 2-3 ครั้ง** - เพื่อความแม่นยำ
3. **ทำความสะอาดเซ็นเซอร์** - หลังใช้ทุกครั้ง
4. **Backup ข้อมูล** - สำรองข้อมูลสำคัญ
5. **ตั้งชื่อไฟล์อย่างเป็นระบบ** - ง่ายต่อการจัดการ
6. **บันทึก metadata** - เช่น อุณหภูมิ, ความชื้น
7. **ตรวจสอบแบตเตอรี่** - ถ้าเครื่องใช้แบตเตอรี่
8. **Update software** - เมื่อมีเวอร์ชันใหม่

---

## 🆘 ขอความช่วยเหลือ

### ถ้ามีปัญหา
1. อ่าน `docs/MANUAL.md` ส่วน "การแก้ปัญหา"
2. รัน `.\check_system.ps1` ดูสถานะ
3. ตรวจสอบ error message
4. ดูตัวอย่างใน `docs/EXAMPLES.md`

### ติดต่อ
- PalmSens Support: support@palmsens.com
- PalmSens Documentation: https://www.palmsens.com/support/

---

## 📌 สรุป

โปรเจคนี้เป็นแอพพลิเคชันที่สมบูรณ์สำหรับ:
✅ เชื่อมต่อและควบคุมเครื่อง PalmSens  
✅ วัดค่าในเลือดหรือสารชีวภาพอื่น ๆ  
✅ ประมวลผลและวิเคราะห์ข้อมูล  
✅ แสดงผลด้วย GUI ที่ใช้งานง่าย  
✅ บันทึกและจัดการข้อมูล  

**พร้อมใช้งานทันที** หลังทำตามขั้นตอนใน `QUICKSTART.md`

---

**เวอร์ชัน**: 1.0.0  
**สร้างเมื่อ**: ธันวาคม 2025  
**ภาษา**: Python 3.8+  
**Platform**: Windows (แนะนำ)
