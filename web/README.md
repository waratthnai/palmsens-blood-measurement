# 🌐 PalmSens Web App

Flask Web Server พร้อม Modern Mobile UI สำหรับ PalmSens Blood Measurement

## ✨ Features (Updated v2.0)

### 🎨 Modern UI/UX
- **Bottom Navigation** - 4 หน้าหลัก (เชื่อมต่อ, การวัด, กราฟ, ข้อมูล)
- **Custom Dropdown** - เลือกเทคนิคแบบ card-based พร้อม icon และคำอธิบาย
- **Toast Notifications** - แจ้งเตือนแบบสวยงาม 4 ประเภท (ไม่ใช่ alert)
- **Auto Navigation** - เชื่อมต่อสำเร็จ → ย้ายไปหน้าการวัดอัตโนมัติ
- **Smooth Animations** - Fade, slide, float, pulse effects
- **Responsive Design** - Mobile-first, รองรับทุกหน้าจอ
- **PWA Support** - ติดตั้งเป็น Progressive Web App ได้

### 📊 Functionality
- 🔬 **11 Measurement Techniques** - CA, CV, LSV, DPV, SWV, NPV, ACV, POT, OCP, FAM, EIS
- 📈 **Real-time Chart** - แสดงกราฟด้วย Chart.js
- 📊 **Statistics** - Max, Min, Mean, Std deviation
- 💾 **Data Export** - ส่งออก Excel
- 💾 **Local Storage** - บันทึกในเครื่อง
- 📋 **History** - ประวัติการวัด 10 ครั้งล่าสุด
- 🧪 **Mock Mode** - ทดสอบได้โดยไม่ต้องมีเครื่องจริง

---

## 🚀 Quick Start

### 1. ติดตั้ง Dependencies

```powershell
cd web
pip install flask flask-cors pandas numpy matplotlib openpyxl

# หรือใช้ requirements.txt
pip install -r requirements.txt
```

### 2. รัน Web Server

```powershell
python app.py
```

Server จะรันที่:
- **PC:** http://localhost:5000
- **Mobile:** http://192.168.x.x:5000

### 3. เปิดใช้งาน

**บน PC:**
- เปิดเบราว์เซอร์ไปที่: http://localhost:5000

**บนมือถือ:**
1. เชื่อม WiFi เดียวกับ PC
2. ดู IP address จาก terminal (จะแสดงตอนรัน server)
3. เปิดเบราว์เซอร์บนมือถือ ไปที่: http://192.168.x.x:5000

## 📱 วิธีใช้งาน

### 1. เชื่อมต่อเครื่อง
- กดปุ่ม "เชื่อมต่อเครื่อง (Mock)"
- ระบบจะเชื่อมต่อในโหมดทดสอบ

### 2. ตั้งค่าการวัด
- เลือกเทคนิคการวัด
- ปรับพารามิเตอร์ (แรงดัน, เวลา, ฯลฯ)
- กดปุ่ม "เริ่มวัดค่า"

### 3. ดูผลลัพธ์
- กราฟแสดงผลจะปรากฏอัตโนมัติ
- สถิติจะถูกคำนวณและแสดงผล
- สามารถส่งออกข้อมูลเป็น Excel

## 🛠️ API Endpoints

### Status & Connection
- `GET /api/status` - ตรวจสอบสถานะการเชื่อมต่อ
- `POST /api/connect` - เชื่อมต่อเครื่อง
- `POST /api/disconnect` - ตัดการเชื่อมต่อ

### Measurement
- `GET /api/techniques` - รายการเทคนิคการวัด
- `POST /api/measurement/start` - เริ่มการวัด

### Data
- `GET /api/data/latest` - ดึงข้อมูลล่าสุด
- `GET /api/data/statistics` - คำนวณสถิติ
- `POST /api/data/export` - ส่งออกข้อมูล

## 🎨 Technologies Used

### Backend
- **Flask** - Python web framework
- **Flask-CORS** - Cross-Origin Resource Sharing

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling (Mobile-first, Responsive)
- **JavaScript** - Interactivity
- **Chart.js** - Data visualization

## 📂 โครงสร้างไฟล์

```
web/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css     # Styles (mobile-responsive)
│   └── js/
│       └── app.js        # Frontend logic
└── templates/
    └── index.html        # Main HTML
```

## 🔧 การปรับแต่ง

### เปลี่ยน Port
แก้ไขในไฟล์ `app.py`:
```python
app.run(host='0.0.0.0', port=8080, debug=True)
```

### เปลี่ยนสี Theme
แก้ไขในไฟล์ `static/css/style.css`:
```css
:root {
    --primary-color: #your-color;
}
```

## 🌐 Deploy to Production

### ใช้ ngrok (สำหรับทดสอบ)
```bash
pip install pyngrok
ngrok http 5000
```

### ใช้ Gunicorn (สำหรับ production)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📝 Notes

- ตอนนี้ใช้ Mock mode สำหรับการทดสอบ
- เมื่อต้องการใช้เครื่องจริง ให้แก้ไข `app.py` เพื่อใช้ PalmSensConnector แทน MockPalmSensConnector
- Web app รองรับ PWA (Progressive Web App) - สามารถ "Add to Home Screen" บนมือถือได้

## 🐛 Troubleshooting

### ไม่สามารถเข้าถึงจากมือถือ
1. ตรวจสอบว่า PC และมือถือเชื่อม WiFi เดียวกัน
2. ปิด Firewall หรืออนุญาต port 5000
3. ลองใช้ IP address แทน localhost

### กราฟไม่แสดงผล
1. ตรวจสอบ console ในเบราว์เซอร์ (F12)
2. ลองรีเฟรช หน้าเพจ
3. ตรวจสอบว่า Chart.js โหลดสำเร็จ

## 📧 Support

มีปัญหาหรือข้อสงสัย? เปิด issue ใน GitHub repository
