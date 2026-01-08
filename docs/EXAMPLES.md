# 📝 ตัวอย่างโค้ดและการใช้งาน

## ตัวอย่างที่ 1: การเชื่อมต่อพื้นฐาน

```python
from palmsens_connector import PalmSensConnector

# สร้าง connector
connector = PalmSensConnector()

# ค้นหาเครื่อง
devices = connector.discover_devices()

# เชื่อมต่อกับเครื่องแรก
if len(devices) > 0:
    connector.connect(0)
    
    # ดูข้อมูลเครื่อง
    info = connector.get_device_info()
    
    # ตัดการเชื่อมต่อ
    connector.disconnect()
```

## ตัวอย่างที่ 2: การวัดค่า Chronoamperometry

```python
from palmsens_connector import PalmSensConnector
from measurement import MeasurementController

# เชื่อมต่อ
connector = PalmSensConnector()
connector.discover_devices()
connector.connect(0)

# สร้าง controller
controller = MeasurementController(connector)

# ตั้งค่าการวัด
method = controller.setup_chronoamperometry(
    potential=0.5,      # 0.5 V
    duration=10.0,      # 10 วินาที
    interval=0.1        # ทุก 0.1 วินาที
)

# วัดค่า
controller.run_measurement(method)

# ดึงข้อมูล
data = controller.get_measurement_data()
print(f"ได้รับข้อมูล {len(data)} จุด")

# บันทึก
controller.save_data("data/my_measurement.csv")

# ตัดการเชื่อมต่อ
connector.disconnect()
```

## ตัวอย่างที่ 3: การประมวลผลข้อมูล

```python
from data_processor import DataProcessor

# สร้าง processor
processor = DataProcessor()

# โหลดข้อมูลจากไฟล์
processor.load_from_file("data/my_measurement.csv")

# คำนวณสถิติ
stats = processor.calculate_statistics()
print(f"ค่าเฉลี่ย: {stats['mean']:.6e} A")

# ทำให้ข้อมูลเรียบ
processor.smooth_data(window_size=5)

# หา peaks
peaks = processor.detect_peaks()
print(f"พบ peaks {len(peaks)} จุด")

# คำนวณความเข้มข้น (ตัวอย่าง)
concentration = processor.calculate_concentration(
    current_value=stats['mean'],
    calibration_slope=1e6,      # จาก calibration curve
    calibration_intercept=0.0
)
print(f"ความเข้มข้น: {concentration:.2f}")

# ส่งออกเป็น Excel
processor.export_to_excel("data/analysis_results.xlsx")

# พล็อตกราฟ
processor.plot_data(
    show_smoothed=True,
    show_peaks=True,
    save_filename="data/plot.png"
)
```

## ตัวอย่างที่ 4: วงจร Complete

```python
from palmsens_connector import PalmSensConnector
from measurement import MeasurementController
from data_processor import DataProcessor

def complete_measurement_cycle():
    """วงจรการวัดที่สมบูรณ์"""
    
    # 1. เชื่อมต่อ
    print("1. เชื่อมต่อกับเครื่อง...")
    connector = PalmSensConnector()
    devices = connector.discover_devices()
    
    if len(devices) == 0:
        print("ไม่พบเครื่อง")
        return
    
    connector.connect(0)
    
    # 2. วัดค่า
    print("2. เริ่มการวัด...")
    controller = MeasurementController(connector)
    
    method = controller.setup_chronoamperometry(
        potential=0.5,
        duration=10.0,
        interval=0.1
    )
    
    controller.run_measurement(method)
    
    # 3. ประมวลผลข้อมูล
    print("3. ประมวลผลข้อมูล...")
    processor = DataProcessor()
    processor.load_from_measurement(controller.get_measurement_data())
    
    # คำนวณสถิติ
    stats = processor.calculate_statistics()
    
    # ทำให้เรียบและหา peaks
    processor.smooth_data(window_size=5)
    peaks = processor.detect_peaks()
    
    # 4. บันทึกผลลัพธ์
    print("4. บันทึกผลลัพธ์...")
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    controller.save_data(f"data/measurement_{timestamp}.csv")
    processor.export_to_excel(f"data/analysis_{timestamp}.xlsx")
    processor.plot_data(
        show_smoothed=True,
        show_peaks=True,
        save_filename=f"data/plot_{timestamp}.png"
    )
    
    # 5. ตัดการเชื่อมต่อ
    print("5. ตัดการเชื่อมต่อ...")
    connector.disconnect()
    
    print("\n✅ เสร็จสิ้น!")
    print(f"   - ข้อมูล: {len(controller.measurement_data)} จุด")
    print(f"   - ค่าเฉลี่ย: {stats['mean']:.6e} A")
    print(f"   - Peaks: {len(peaks)} จุด")

# รัน
if __name__ == "__main__":
    complete_measurement_cycle()
```

## ตัวอย่างที่ 5: การทำ Calibration

```python
from palmsens_connector import PalmSensConnector
from measurement import MeasurementController
import numpy as np
import matplotlib.pyplot as plt

def create_calibration_curve():
    """สร้าง calibration curve"""
    
    # ความเข้มข้น standards (หน่วย: mg/dL หรือ mmol/L)
    concentrations = [0, 50, 100, 200, 400]
    
    # เชื่อมต่อเครื่อง
    connector = PalmSensConnector()
    connector.discover_devices()
    connector.connect(0)
    
    controller = MeasurementController(connector)
    
    # วัดแต่ละ concentration
    currents = []
    
    for conc in concentrations:
        input(f"\nใส่ sample ความเข้มข้น {conc} แล้วกด Enter...")
        
        # วัด
        method = controller.setup_chronoamperometry(
            potential=0.5,
            duration=5.0,
            interval=0.1
        )
        
        controller.run_measurement(method)
        data = controller.get_measurement_data()
        
        # ใช้ค่าเฉลี่ยของกระแส
        avg_current = np.mean([d['current'] for d in data])
        currents.append(avg_current)
        
        print(f"Concentration {conc}: Current = {avg_current:.6e} A")
    
    # ตัดการเชื่อมต่อ
    connector.disconnect()
    
    # สร้าง calibration curve (linear regression)
    coeffs = np.polyfit(currents, concentrations, 1)
    slope = coeffs[0]
    intercept = coeffs[1]
    
    print(f"\n📊 Calibration Curve:")
    print(f"   Slope: {slope:.2f}")
    print(f"   Intercept: {intercept:.2f}")
    print(f"   สมการ: Concentration = {slope:.2f} × Current + {intercept:.2f}")
    
    # พล็อต
    plt.figure(figsize=(10, 6))
    plt.scatter(currents, concentrations, s=100, label='ข้อมูลจริง')
    
    # เส้นแนวโน้ม
    current_fit = np.linspace(min(currents), max(currents), 100)
    conc_fit = slope * current_fit + intercept
    plt.plot(current_fit, conc_fit, 'r-', label='Calibration curve')
    
    plt.xlabel('Current (A)')
    plt.ylabel('Concentration (mg/dL)')
    plt.title('Calibration Curve')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('data/calibration_curve.png', dpi=300)
    plt.show()
    
    # บันทึกค่า calibration
    with open('data/calibration_params.txt', 'w') as f:
        f.write(f"Slope: {slope}\n")
        f.write(f"Intercept: {intercept}\n")
    
    return slope, intercept

# รัน
if __name__ == "__main__":
    slope, intercept = create_calibration_curve()
```

## ตัวอย่างที่ 6: การวัดหลายตัวอย่าง

```python
from palmsens_connector import PalmSensConnector
from measurement import MeasurementController
from data_processor import DataProcessor
from datetime import datetime
import pandas as pd

def measure_multiple_samples(num_samples=5):
    """วัดตัวอย่างหลายตัว"""
    
    # เชื่อมต่อ
    connector = PalmSensConnector()
    connector.discover_devices()
    connector.connect(0)
    
    controller = MeasurementController(connector)
    
    # เก็บผลลัพธ์
    results = []
    
    for i in range(num_samples):
        sample_id = input(f"\nตัวอย่างที่ {i+1} - ใส่ ID: ")
        input("ใส่ตัวอย่างแล้วกด Enter...")
        
        # วัด
        method = controller.setup_chronoamperometry(
            potential=0.5,
            duration=10.0,
            interval=0.1
        )
        
        controller.run_measurement(method)
        
        # ประมวลผล
        processor = DataProcessor()
        processor.load_from_measurement(controller.get_measurement_data())
        stats = processor.calculate_statistics()
        
        # คำนวณความเข้มข้น (ใช้ calibration)
        calibration_slope = 1e6  # ตัวอย่าง
        calibration_intercept = 0.0
        
        concentration = processor.calculate_concentration(
            current_value=stats['mean'],
            calibration_slope=calibration_slope,
            calibration_intercept=calibration_intercept
        )
        
        # บันทึกผล
        result = {
            'Sample_ID': sample_id,
            'Timestamp': datetime.now(),
            'Mean_Current': stats['mean'],
            'Std_Current': stats['std'],
            'Concentration': concentration,
            'Data_Points': stats['count']
        }
        results.append(result)
        
        print(f"✅ ตัวอย่าง {sample_id}: Concentration = {concentration:.2f}")
    
    # ตัดการเชื่อมต่อ
    connector.disconnect()
    
    # สร้าง DataFrame และบันทึก
    df = pd.DataFrame(results)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    df.to_excel(f"data/batch_results_{timestamp}.xlsx", index=False)
    
    print(f"\n✅ วัดเสร็จ {num_samples} ตัวอย่าง")
    print(f"   บันทึกที่: data/batch_results_{timestamp}.xlsx")
    
    return df

# รัน
if __name__ == "__main__":
    df = measure_multiple_samples(num_samples=3)
    print("\nสรุปผลลัพธ์:")
    print(df)
```

## ตัวอย่างที่ 7: Custom Analysis Function

```python
from data_processor import DataProcessor
import numpy as np

def analyze_blood_glucose(data_file, calibration_slope, calibration_intercept):
    """
    วิเคราะห์ค่าน้ำตาลในเลือด
    
    Args:
        data_file: ไฟล์ข้อมูลการวัด
        calibration_slope: ค่า slope จาก calibration
        calibration_intercept: ค่า intercept จาก calibration
    
    Returns:
        dict: ผลการวิเคราะห์
    """
    
    processor = DataProcessor()
    processor.load_from_file(data_file)
    
    # คำนวณสถิติ
    stats = processor.calculate_statistics()
    
    # คำนวณความเข้มข้น
    concentration = processor.calculate_concentration(
        current_value=stats['mean'],
        calibration_slope=calibration_slope,
        calibration_intercept=calibration_intercept
    )
    
    # ประเมินผล (ตัวอย่าง: น้ำตาลในเลือด)
    if concentration < 70:
        status = "ต่ำ"
        recommendation = "ควรรับประทานอาหาร"
    elif concentration <= 100:
        status = "ปกติ"
        recommendation = "อยู่ในเกณฑ์ปกติ"
    elif concentration <= 125:
        status = "สูงเล็กน้อย"
        recommendation = "ควรติดตามอาการ"
    else:
        status = "สูง"
        recommendation = "ควรพบแพทย์"
    
    result = {
        'concentration': concentration,
        'unit': 'mg/dL',
        'status': status,
        'recommendation': recommendation,
        'mean_current': stats['mean'],
        'std_current': stats['std'],
        'data_quality': 'Good' if stats['std'] < stats['mean'] * 0.1 else 'Check'
    }
    
    return result

# ใช้งาน
result = analyze_blood_glucose(
    data_file="data/measurement_20241208_120000.csv",
    calibration_slope=1e6,
    calibration_intercept=0.0
)

print(f"ความเข้มข้น: {result['concentration']:.1f} {result['unit']}")
print(f"สถานะ: {result['status']}")
print(f"คำแนะนำ: {result['recommendation']}")
print(f"คุณภาพข้อมูล: {result['data_quality']}")
```

---

## การ Customize โค้ด

### เพิ่ม Measurement Technique ใหม่

แก้ไขไฟล์ `src/measurement.py`:

```python
def setup_differential_pulse_voltammetry(self, ...):
    """ตั้งค่า DPV"""
    from PalmSens.Techniques import DifferentialPulseVoltammetry
    
    dpv_method = DifferentialPulseVoltammetry()
    # ตั้งค่าพารามิเตอร์
    # ...
    
    return dpv_method
```

### เพิ่มฟีเจอร์ใน GUI

แก้ไขไฟล์ `src/gui.py` เพิ่มปุ่มหรือฟังก์ชันใหม่

### สร้าง REST API

สร้างไฟล์ `src/api.py`:

```python
from fastapi import FastAPI
from palmsens_connector import PalmSensConnector
from measurement import MeasurementController

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "PalmSens API running"}

@app.post("/measure")
def measure(potential: float, duration: float):
    # Logic การวัด
    pass

# รัน: uvicorn api:app --reload
```
