# 📱 วิธีรัน Server บนมือถือเพื่อใช้งานอุปกรณ์ PalmSens

## เหตุผล
- อุปกรณ์ **Sensit/Smart PalmSens** เสียบที่มือถือผ่าน USB OTG
- Server ต้องรันบนมือถือเพื่อเข้าถึง USB Serial Port
- แอพ Android จะเข้าถึง Server ที่รันบนมือถือเครื่องเดียวกัน (localhost)

## วิธีติดตั้ง (มือถือ Android)

### ขั้นตอน 1: ติดตั้ง Termux
1. ดาวน์โหลด **Termux** จาก F-Droid (https://f-droid.org/packages/com.termux/)
2. เปิด Termux แล้วรันคำสั่ง:

```bash
# อัพเดท packages
pkg update && pkg upgrade -y

# ติดตั้ง Python
pkg install python -y

# ติดตั้ง Python packages ที่จำเป็น
pip install flask pyserial numpy
```

### ขั้นตอน 2: คัดลอกไฟล์โปรเจค
1. คัดลอกโฟลเดอร์ `project_t_oak` ไปยังมือถือ
2. ใน Termux, ไปที่โฟลเดอร์:

```bash
cd /storage/emulated/0/Download/project_t_oak
# หรือ
cd ~/storage/downloads/project_t_oak
```

### ขั้นตอน 3: ให้สิทธิ์ Termux เข้าถึง Storage
```bash
termux-setup-storage
# กด Allow เมื่อมีข้อความขออนุญาต
```

### ขั้นตอน 4: เชื่อมต่ออุปกรณ์ PalmSens
1. เสียบอุปกรณ์ **Sensit/Smart PalmSens** เข้ากับมือถือผ่าน USB OTG
2. ตรวจสอบว่ามีอุปกรณ์:

```bash
# ใน Termux
python -c "import serial.tools.list_ports; [print(p.device, p.description) for p in serial.tools.list_ports.comports()]"
```

ควรเห็น: `/dev/ttyUSB0` หรือ `/dev/ttyACM0`

### ขั้นตอน 5: รัน Server
```bash
cd project_t_oak
python mobile_server.py
```

Server จะรันที่: **http://localhost:5000**

### ขั้นตอน 6: เปิดแอพ Android
1. เปิดแอพ PalmSens (APK ที่ build ไว้)
2. แอพจะเชื่อมต่อไปที่ `http://localhost:5000` โดยอัตโนมัติ
3. กด **Connect** → จะเห็นอุปกรณ์ PalmSens ที่เสียบอยู่
4. เลือกอุปกรณ์ → เชื่อมต่อสำเร็จ
5. เลือก Technique → Start Measurement

## การตั้งค่า APK ให้ใช้ localhost

แก้ไขไฟล์ `MainActivity.java` ให้ใช้ localhost:

```java
private static final String SERVER_URL = "http://localhost:5000";
```

จากนั้น build APK ใหม่:

```bash
cd android_app
./gradlew assembleDebug
```

## หมายเหตุสำคัญ

### สิทธิ์ USB (Android)
- Android อาจต้องการสิทธิ์พิเศษในการเข้าถึง USB Serial
- ติดตั้ง USB Serial Driver: https://github.com/felHR85/UsbSerial

### Baudrate ของ PalmSens
- **115200** baud (default สำหรับ PalmSens)
- ถ้าไม่ได้ ลอง: 9600, 19200, 38400, 57600

### ทดสอบการเชื่อมต่อ USB

```python
import serial
import serial.tools.list_ports

# แสดงอุปกรณ์ทั้งหมด
ports = serial.tools.list_ports.comports()
for p in ports:
    print(f"{p.device}: {p.description} ({p.manufacturer})")

# ทดสอบเปิด Serial
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1)
print(f"Connected: {ser.is_open}")
ser.close()
```

## ปัญหาที่อาจพบ

### 1. Permission denied: '/dev/ttyUSB0'
```bash
# ใน Termux (ต้อง root)
su
chmod 666 /dev/ttyUSB0
```

### 2. ไม่เห็นอุปกรณ์ USB
- ตรวจสอบสาย USB OTG
- ลองถอดแล้วเสียบใหม่
- Restart Termux

### 3. Server ไม่รัน
```bash
# ตรวจสอบว่า Port 5000 ว่างหรือไม่
netstat -an | grep 5000

# Kill process ที่ใช้ Port 5000
pkill -f mobile_server.py
```

## Alternative: QPython

ถ้าไม่ต้องการใช้ Termux, ใช้ **QPython** แทน:
1. ติดตั้ง QPython3 จาก Play Store
2. คัดลอกไฟล์โปรเจคไปยังโฟลเดอร์ QPython
3. เปิดไฟล์ `mobile_server.py` ใน QPython แล้วกด Run

---

## สรุปขั้นตอนสั้นๆ

```bash
# 1. ติดตั้ง Termux + Python
pkg install python && pip install flask pyserial numpy

# 2. ไปที่โฟลเดอร์โปรเจค
cd ~/storage/downloads/project_t_oak

# 3. รัน Server
python mobile_server.py

# 4. เปิดแอพ Android → จะเชื่อมต่อ localhost:5000 อัตโนมัติ
```

เสร็จแล้ว! พร้อมใช้งานกับอุปกรณ์จริง 🎉
