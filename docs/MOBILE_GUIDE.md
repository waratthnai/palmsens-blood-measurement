# คู่มือติดตั้งและใช้งานบนมือถือ

## 📱 ติดตั้งบน Android

### วิธีที่ 1: ใช้ Termux + Python (แนะนำ)

**ข้อดี:**
- ฟรี 100%
- รัน Python code ได้จริง
- เชื่อมต่อ PalmSens ผ่าน USB OTG ได้

**ข้อเสีย:**
- UI ไม่สวยเท่า native app
- ต้องใช้ USB OTG cable

**ขั้นตอนการติดตั้ง:**

1. **ติดตั้ง Termux**
   - ดาวน์โหลดจาก F-Droid: https://f-droid.org/packages/com.termux/
   - หรือจาก GitHub: https://github.com/termux/termux-app/releases

2. **ติดตั้ง Python และ dependencies**
   ```bash
   pkg update
   pkg install python python-pip git
   pip install --upgrade pip
   ```

3. **Clone โปรเจค**
   ```bash
   cd ~/storage/shared
   git clone https://github.com/your-repo/project_t_oak.git
   cd project_t_oak
   ```

4. **ติดตั้ง packages**
   ```bash
   pip install numpy pandas matplotlib
   pip install pythonnet  # อาจมีปัญหาบน ARM
   ```

5. **รันแอพ**
   ```bash
   python src/gui.py
   ```

**⚠️ ข้อจำกัด:**
- `pythonnet` (สำหรับ .NET interop) อาจรันไม่ได้บน Android ARM
- ต้องใช้ Mock mode แทน
- tkinter GUI อาจแสดงผลไม่ดีบน Android

---

### วิธีที่ 2: สร้าง Android App ด้วย Kivy/KivyMD

**ข้อดี:**
- UI สวยงาม native-like
- ประสบการณ์การใช้งานดีกว่า
- สามารถ deploy เป็น APK

**ข้อเสีย:**
- ต้องเขียน UI ใหม่
- ไม่รองรับ PalmSens SDK (ต้องใช้ Mock หรือ Web API)

**โครงสร้างที่ต้องทำ:**

```
mobile/
├── main.py              # Kivy main app
├── screens/
│   ├── connection.py    # หน้าเชื่อมต่อ
│   ├── measurement.py   # หน้าวัดค่า
│   └── results.py       # หน้าผลลัพธ์
├── buildozer.spec       # Config สำหรับ build APK
└── requirements.txt
```

**ติดตั้ง Kivy:**
```bash
pip install kivy kivymd
```

**สร้าง APK:**
```bash
pip install buildozer
buildozer init
buildozer -v android debug
```

---

### วิธีที่ 3: Web App (แนะนำที่สุดสำหรับมือถือ)

**ข้อดี:**
- ใช้งานได้ทั้ง Android และ iOS
- ไม่ต้องติดตั้ง
- อัพเดทง่าย
- Responsive design

**ข้อเสีย:**
- ต้องมี server (หรือใช้ ngrok)
- ต้องเขียน backend API

**Technology Stack:**
- **Backend:** Flask/FastAPI (Python)
- **Frontend:** HTML + CSS + JavaScript
- **Charting:** Chart.js / Plotly.js

**โครงสร้าง:**

```
web/
├── app.py                    # Flask/FastAPI backend
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── app.js
│   └── img/
├── templates/
│   ├── index.html
│   ├── measurement.html
│   └── results.html
└── api/
    ├── connection.py
    ├── measurement.py
    └── data.py
```

**ตัวอย่างโค้ด Flask:**

```python
# web/app.py
from flask import Flask, render_template, jsonify, request
from src.measurement import MeasurementController
from tests.mock_palmsens import MockMeasurementController

app = Flask(__name__)

# ใช้ Mock controller
controller = MockMeasurementController()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/measurement/start', methods=['POST'])
def start_measurement():
    data = request.json
    technique = data.get('technique', 'CA')
    
    if technique == 'CA':
        method = controller.setup_chronoamperometry(
            potential=data.get('potential', 0.5),
            duration=data.get('duration', 10)
        )
    
    controller.run_measurement(method)
    
    return jsonify({
        'status': 'success',
        'data': controller.get_measurement_data()
    })

@app.route('/api/data/latest')
def get_latest_data():
    return jsonify(controller.get_measurement_data())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

**รัน Web App:**
```bash
cd web
pip install flask
python app.py
```

**เข้าถึงจากมือถือ:**
- เชื่อม WiFi เดียวกับ PC
- เปิดเบราว์เซอร์ไปที่: `http://192.168.x.x:5000`
- หรือใช้ ngrok: `ngrok http 5000`

---

## 🍎 ติดตั้งบน iOS

**ข้อจำกัด:**
- ไม่สามารถติดตั้ง Python app ตรงๆ ได้
- ไม่มี USB OTG สำหรับเชื่อมต่อเครื่อง PalmSens

**ทางเลือก:**
1. **Web App** (แนะนำที่สุด)
   - ใช้งานผ่าน Safari
   - สามารถ "Add to Home Screen" ทำเป็น PWA

2. **Pythonista App**
   - ซื้อจาก App Store (ประมาณ $10)
   - รัน Python ได้บน iOS
   - แต่ไม่รองรับ pythonnet

3. **สร้าง iOS App ด้วย Kivy**
   - ต้องมี Mac สำหรับ build
   - ใช้ toolchain `kivy-ios`

---

## 🎯 แนะนำสำหรับการใช้งานจริง

### สถานการณ์ที่ 1: ใช้งานกับเครื่อง PalmSens จริง
**✅ ใช้ PC/Laptop**
- PalmSens SDK รองรับเฉพาะ Windows
- การเชื่อมต่อ USB มีเสถียรภาพสูง
- ประมวลผลข้อมูลได้เร็ว

### สถานการณ์ที่ 2: ดูข้อมูลบนมือถือ
**✅ ใช้ Web App**
- PC วัดค่าและเก็บข้อมูล
- มือถือดูผลลัพธ์แบบ real-time
- ทำงานร่วมกันผ่าน WiFi

### สถานการณ์ที่ 3: ทดสอบ/สาธิต (ไม่มีเครื่องจริง)
**✅ ใช้ Mock mode บน Android (Termux)**
- แสดงการทำงานของแอพ
- ทดสอบ UI/UX
- สาธิตให้ผู้ใช้ดู

---

## 🛠️ สิ่งที่ต้องเตรียม

### สำหรับ Android + USB OTG:
1. มือถือ Android ที่รองรับ USB OTG
2. USB OTG cable/adapter
3. เครื่อง PalmSens
4. Termux app
5. แบตเตอรี่สำรอง (การวัดใช้พลังงาน)

### สำหรับ Web App:
1. PC/Laptop (เป็น server)
2. มือถือ (client)
3. WiFi หรือ Internet
4. เบราว์เซอร์ที่ทันสมัย

---

## 📝 ข้อแนะนำเพิ่มเติม

1. **ถ้าต้องการแอพมือถือจริงๆ** → สร้าง Web App
2. **ถ้าต้องการทดสอบบนมือถือ** → ใช้ Termux + Mock mode
3. **ถ้าต้องการ native app สวยๆ** → เรียนรู้ Kivy/KivyMD
4. **ถ้าต้องการใช้งานจริงกับเครื่อง** → ใช้ PC/Laptop

---

## 🚀 Quick Start: Web App Version

ผมแนะนำให้สร้าง Web App เพราะ:
- ใช้งานง่าย
- รองรับทุกแพลตฟอร์ม
- ไม่ต้องติดตั้ง
- อัพเดทง่าย

ต้องการให้ผมสร้าง Web App version ให้ไหมครับ? 🎨
