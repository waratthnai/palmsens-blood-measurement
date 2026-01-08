# 🧪 การทดสอบโดยไม่ต้องมีเครื่อง PalmSens

## ภาพรวม

โปรเจคนี้สามารถทดสอบได้โดยไม่ต้องมีเครื่อง PalmSens จริง โดยใช้ **Mock Objects** (วัตถุจำลอง)

---

## 📁 ไฟล์ที่เกี่ยวข้อง

- **`tests/mock_palmsens.py`** - วัตถุจำลองเครื่อง PalmSens และ Measurement
- **`tests/test_connector.py`** - ทดสอบ Connector (ใช้ Mock)
- **`tests/test_measurement.py`** - ทดสอบ Measurement (ใช้ Mock)
- **`tests/test_data_processor.py`** - ทดสอบ Data Processor
- **`tests/run_tests.py`** - รันทดสอบทั้งหมด

---

## 🚀 วิธีรันการทดสอบ

### วิธีที่ 1: รันทดสอบทั้งหมด

```powershell
# เปิด virtual environment
.\venv\Scripts\Activate.ps1

# รันทดสอบ
python tests\run_tests.py
```

### วิธีที่ 2: รันแต่ละไฟล์

```powershell
# ทดสอบ Connector
python tests\test_connector.py

# ทดสอบ Measurement
python tests\test_measurement.py

# ทดสอบ Data Processor
python tests\test_data_processor.py
```

### วิธีที่ 3: ทดสอบ Mock System โดยตรง

```powershell
# รันตัวอย่างการใช้ Mock
python tests\mock_palmsens.py
```

---

## 🎭 Mock Objects คืออะไร?

Mock Objects คือ **วัตถุจำลอง** ที่ทำงานเหมือนวัตถุจริง แต่:
- ✅ **ไม่ต้องมีฮาร์ดแวร์จริง** (ไม่ต้องมีเครื่อง PalmSens)
- ✅ **สร้างข้อมูลทดสอบ** (ข้อมูลจำลองที่คาดเดาได้)
- ✅ **ทดสอบได้เร็ว** (ไม่ต้องรอเครื่องจริง)
- ✅ **ควบคุมได้** (กำหนดผลลัพธ์ที่ต้องการ)

---

## 📦 Mock Classes ที่มี

### 1. MockPalmSensConnector
จำลองการเชื่อมต่อกับเครื่อง PalmSens

**ฟังก์ชัน:**
- `discover_devices()` - ค้นหาเครื่อง (คืนค่าเครื่อง mock)
- `connect(index)` - เชื่อมต่อ (เชื่อมต่อกับเครื่อง mock)
- `disconnect()` - ตัดการเชื่อมต่อ
- `get_device_info()` - ดูข้อมูลเครื่อง mock

### 2. MockMeasurementController
จำลองการวัดค่าและสร้างข้อมูลทดสอบ

**ฟังก์ชัน:**
- `setup_chronoamperometry()` - ตั้งค่า CA
- `setup_cyclic_voltammetry()` - ตั้งค่า CV
- `run_measurement()` - วัดค่า (สร้างข้อมูลจำลอง)
- `get_measurement_data()` - ดึงข้อมูล
- `save_data()` - บันทึกข้อมูล

### 3. MockDevice, MockComm, MockDiscoveredDevices
วัตถุเสริมต่าง ๆ ที่จำลอง PalmSens SDK

---

## 💡 ตัวอย่างการใช้งาน Mock

### ตัวอย่างที่ 1: ทดสอบ Connector

```python
from tests.mock_palmsens import MockPalmSensConnector

# สร้าง connector (ไม่ต้องมีเครื่องจริง)
connector = MockPalmSensConnector()

# ค้นหาเครื่อง
devices = connector.discover_devices()
print(f"พบเครื่อง: {devices}")

# เชื่อมต่อ
connector.connect(0)
print(f"เชื่อมต่อแล้ว: {connector.is_connected}")

# ตัดการเชื่อมต่อ
connector.disconnect()
```

### ตัวอย่างที่ 2: ทดสอบการวัดค่า

```python
from tests.mock_palmsens import MockPalmSensConnector, MockMeasurementController

# เชื่อมต่อ (mock)
connector = MockPalmSensConnector()
connector.connect(0)

# สร้าง controller (mock)
controller = MockMeasurementController(connector)

# ตั้งค่าและวัด
method = controller.setup_chronoamperometry(
    potential=0.5,
    duration=5.0,
    interval=0.1
)

# วัดค่า (จะได้ข้อมูลจำลอง)
controller.run_measurement(method)

# ดูข้อมูล
data = controller.get_measurement_data()
print(f"ได้ข้อมูล {len(data)} จุด")

# ดูตัวอย่างข้อมูล
for i, point in enumerate(data[:3]):
    print(f"จุดที่ {i+1}: เวลา={point['time']:.2f}s, กระแส={point['current']:.6e}A")
```

### ตัวอย่างที่ 3: ทดสอบ Data Processor กับข้อมูล Mock

```python
from tests.mock_palmsens import MockPalmSensConnector, MockMeasurementController
from src.data_processor import DataProcessor

# วัดค่า (mock)
connector = MockPalmSensConnector()
connector.connect(0)

controller = MockMeasurementController(connector)
method = controller.setup_chronoamperometry(potential=0.5, duration=3.0, interval=0.1)
controller.run_measurement(method)

# ประมวลผลข้อมูล mock
processor = DataProcessor()
processor.load_from_measurement(controller.get_measurement_data())

# คำนวณสถิติ
stats = processor.calculate_statistics()
print(f"ค่าเฉลี่ย: {stats['mean']:.6e} A")
print(f"ส่วนเบี่ยงเบน: {stats['std']:.6e} A")

# ส่งออก Excel
processor.export_to_excel("data/test_mock_analysis.xlsx")
```

---

## 🔄 การสลับระหว่าง Mock และของจริง

### ในไฟล์ทดสอบ (test_*.py)

**ใช้ Mock:**
```python
from tests.mock_palmsens import MockPalmSensConnector as PalmSensConnector
from tests.mock_palmsens import MockMeasurementController as MeasurementController
```

**ใช้ของจริง:**
```python
from src.palmsens_connector import PalmSensConnector
from src.measurement import MeasurementController
```

### ในโค้ดหลัก

สร้างไฟล์ `config.py`:
```python
# config.py
USE_MOCK = True  # เปลี่ยนเป็น False เมื่อมีเครื่องจริง

if USE_MOCK:
    from tests.mock_palmsens import MockPalmSensConnector as Connector
    from tests.mock_palmsens import MockMeasurementController as Controller
else:
    from src.palmsens_connector import PalmSensConnector as Connector
    from src.measurement import MeasurementController as Controller
```

---

## ✅ ผลลัพธ์ที่คาดหวัง

เมื่อรัน `python tests\run_tests.py` จะเห็น:

```
======================================================================
Running All Tests (with Mock - No PalmSens Device Required)
======================================================================

test_check_connection_when_not_connected (test_connector.TestPalmSensConnector) ... ok
test_connect_success (test_connector.TestPalmSensConnector) ... ok
test_connector_initialization (test_connector.TestPalmSensConnector) ... ok
test_disconnect_success (test_connector.TestPalmSensConnector) ... ok
test_discover_devices_returns_list (test_connector.TestPalmSensConnector) ... ok
test_get_device_info (test_connector.TestPalmSensConnector) ... ok

test_controller_initialization (test_measurement.TestMeasurementController) ... ok
test_get_measurement_data (test_measurement.TestMeasurementController) ... ok
test_run_measurement (test_measurement.TestMeasurementController) ... ok
test_save_data (test_measurement.TestMeasurementController) ... ok
test_setup_chronoamperometry (test_measurement.TestMeasurementController) ... ok
test_setup_cyclic_voltammetry (test_measurement.TestMeasurementController) ... ok

test_calculate_concentration (test_data_processor.TestDataProcessor) ... ok
test_calculate_statistics (test_data_processor.TestDataProcessor) ... ok
test_detect_peaks (test_data_processor.TestDataProcessor) ... ok
test_load_from_measurement (test_data_processor.TestDataProcessor) ... ok
test_processor_initialization (test_data_processor.TestDataProcessor) ... ok
test_smooth_data (test_data_processor.TestDataProcessor) ... ok

----------------------------------------------------------------------
Ran 18 tests in 0.XXXs

OK

======================================================================
Test Summary
======================================================================
Tests run: 18
Successes: 18
Failures: 0
Errors: 0

✅ All tests passed!
```

---

## 🎯 ข้อดีของการใช้ Mock

1. **ไม่ต้องมีฮาร์ดแวร์** - ทดสอบได้ทันทีโดยไม่ต้องรอเครื่อง
2. **ทดสอบเร็ว** - ไม่ต้องรอการวัดจริง
3. **ควบคุมได้** - กำหนดผลลัพธ์ที่ต้องการ
4. **ทดสอบ Edge Cases** - ทดสอบกรณีที่ยากในเครื่องจริง
5. **พัฒนาต่อเนื่อง** - ไม่ต้องหยุดรอฮาร์ดแวร์

---

## 🔍 การ Debug

### แสดงข้อความ Mock

Mock Objects จะแสดงข้อความที่มี `[MOCK]` เพื่อบอกว่าใช้ระบบจำลอง:

```
🔍 [MOCK] กำลังค้นหาเครื่อง PalmSens...
✅ [MOCK] พบเครื่อง 1 เครื่อง:
  1. EmstatPico - Mock Device 001
🔌 [MOCK] กำลังเชื่อมต่อกับเครื่อง (index: 0)...
✅ [MOCK] เชื่อมต่อสำเร็จกับ: EmstatPico - Mock Device 001
```

---

## 📝 สรุป

- ✅ สามารถทดสอบได้โดยไม่ต้องมีเครื่อง PalmSens
- ✅ ใช้ Mock Objects จำลองการทำงาน
- ✅ รัน `python tests\run_tests.py` เพื่อทดสอบทั้งหมด
- ✅ ทดสอบได้เร็วและควบคุมได้ง่าย
- ✅ เหมาะสำหรับการพัฒนาและ CI/CD

---

**เวอร์ชัน**: 1.0  
**อัพเดท**: 8 ธันวาคม 2025
