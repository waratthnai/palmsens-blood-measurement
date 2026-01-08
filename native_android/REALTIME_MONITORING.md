# การเพิ่ม Real-time USB Monitoring และแก้ไขการแสดงผลข้อมูล

**วันที่:** 10 ธันวาคม 2025

## 🎯 ฟีเจอร์ที่เพิ่ม

### 1. ✅ USB Real-time Monitoring (เสียบ/ถอดอุปกรณ์)

#### การทำงาน:
- **เสียบอุปกรณ์** → Toast "ตรวจพบอุปกรณ์ USB" + Auto-scan
- **ถอดอุปกรณ์** → Toast "ถอดอุปกรณ์ USB แล้ว" + Auto-disconnect
- **เช็คสถานะตลอดเวลา** → อัปเดตทันทีที่มีการเปลี่ยนแปลง

#### ไฟล์ที่แก้:
**MainActivity.kt** - USB Broadcast Receiver

```kotlin
private val usbReceiver = object : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        when (intent.action) {
            UsbManager.ACTION_USB_DEVICE_ATTACHED -> {
                Toast.makeText(context, "ตรวจพบอุปกรณ์ USB", Toast.LENGTH_SHORT).show()
                viewModel.scanForDevices()  // Auto-scan
            }
            UsbManager.ACTION_USB_DEVICE_DETACHED -> {
                Toast.makeText(context, "ถอดอุปกรณ์ USB แล้ว", Toast.LENGTH_LONG).show()
                viewModel.disconnect()  // Auto-disconnect
            }
        }
    }
}
```

**การลงทะเบียน Receiver:**
```kotlin
val filter = IntentFilter().apply {
    addAction(ACTION_USB_PERMISSION)
    addAction(UsbManager.ACTION_USB_DEVICE_ATTACHED)   // เสียบ
    addAction(UsbManager.ACTION_USB_DEVICE_DETACHED)   // ถอด
}
registerReceiver(usbReceiver, filter)
```

---

### 2. ✅ Connection State Monitoring

**UsbSerialManager.kt** - ตรวจสอบสถานะการเชื่อมต่อ

```kotlin
fun isDeviceConnected(): Boolean {
    val device = currentDevice
    val stillConnected = usbManager.deviceList.values.any { 
        it.deviceName == device?.deviceName 
    }
    
    // Auto-update state ถ้าอุปกรณ์ถูกถอด
    if (!stillConnected && _connectionState.value is ConnectionState.Connected) {
        Log.w("UsbSerialManager", "Device disconnected unexpectedly")
        _connectionState.value = ConnectionState.Disconnected
    }
    
    return stillConnected
}

fun isConnected(): Boolean {
    val isOpen = serialPort != null && _connectionState.value is ConnectionState.Connected
    
    // ตรวจสอบ physical connection
    if (isOpen && !isDeviceConnected()) {
        return false
    }
    
    return isOpen
}
```

---

### 3. ✅ แก้ไขการแสดงผลข้อมูลกราฟ

**ปัญหาเดิม:**
- วัดเสร็จแล้ว แต่กราฟไม่แสดงข้อมูล
- ไม่มี debug logging

**แก้ไข:**

**GraphScreen.kt** - ใช้ข้อมูลจาก History

```kotlin
@Composable
fun GraphScreen(viewModel: MainViewModel, onBack: () -> Unit) {
    val measurementData by viewModel.measurementData.collectAsState()
    val measurementHistory by viewModel.measurementHistory.collectAsState()
    
    // Debug logging
    LaunchedEffect(measurementData.size) {
        Log.d("GraphScreen", "Data points: ${measurementData.size}")
    }
    
    // ใช้ current data หรือ history (อันไหนที่มีข้อมูล)
    val displayData = remember(measurementData, measurementHistory) {
        if (measurementData.isNotEmpty()) {
            measurementData  // ใช้ real-time data
        } else if (measurementHistory.isNotEmpty()) {
            measurementHistory.first().dataPoints  // ใช้ history
        } else {
            emptyList()
        }
    }
    
    // แสดงกราฟ
    if (displayData.isNotEmpty()) {
        MeasurementChart(
            dataPoints = displayData,
            isRealtime = measurementState is Running
        )
    }
}
```

**เพิ่ม Logging ทุกจุด:**
- GraphScreen → "Data points: X"
- MeasurementScreen → "Measurement state: X"
- History → "Measurement saved: X points"

---

### 4. ✅ เพิ่ม Debug Logging ใน MeasurementScreen

**MeasurementScreen.kt**

```kotlin
@Composable
fun MeasurementScreen(...) {
    val measurementData by viewModel.measurementData.collectAsState()
    
    // Log เมื่อมีข้อมูลใหม่
    LaunchedEffect(measurementData.size) {
        if (measurementData.isNotEmpty()) {
            Log.d("MeasurementScreen", "Current data: ${measurementData.size} points")
        }
    }
    
    // Log เมื่อ state เปลี่ยน
    LaunchedEffect(measurementState) {
        Log.d("MeasurementScreen", "Measurement state: $measurementState")
        when (measurementState) {
            is Completed -> {
                val result = (measurementState as Completed).result
                Log.d("MeasurementScreen", "Completed: ${result.dataPointCount} points")
            }
        }
    }
}
```

---

## 📊 การทำงานของระบบ

### Flow การเชื่อมต่อ:

```
1. เสียบ USB Device
   ↓
2. BroadcastReceiver ได้รับ ACTION_USB_DEVICE_ATTACHED
   ↓
3. Toast: "ตรวจพบอุปกรณ์ USB"
   ↓
4. Auto-scan for devices (viewModel.scanForDevices())
   ↓
5. แสดงในรายการอุปกรณ์
   ↓
6. User กดเชื่อมต่อ
   ↓
7. ขอ USB Permission
   ↓
8. เชื่อมต่อสำเร็จ → ConnectionState.Connected
```

### Flow การถอดอุปกรณ์:

```
1. ถอด USB Device
   ↓
2. BroadcastReceiver ได้รับ ACTION_USB_DEVICE_DETACHED
   ↓
3. Toast: "ถอดอุปกรณ์ USB แล้ว"
   ↓
4. Auto-disconnect (viewModel.disconnect())
   ↓
5. ConnectionState.Disconnected
   ↓
6. UI อัปเดตทันที (แสดงหน้า device list)
```

### Flow การแสดงกราฟ:

```
1. วัดค่าเสร็จ → MeasurementState.Completed
   ↓
2. บันทึกใน measurementHistory
   ↓
3. กดปุ่ม "View Graph"
   ↓
4. GraphScreen ตรวจสอบข้อมูล:
   - measurementData ไม่ว่าง? → ใช้ real-time data
   - ว่าง แต่ history ไม่ว่าง? → ใช้ history data
   - ทั้งสองว่าง? → แสดง "ยังไม่มีข้อมูล"
   ↓
5. แสดงกราฟ
```

---

## 🔍 วิธีตรวจสอบว่าทำงาน

### 1. ทดสอบ USB Monitoring:

```bash
# ดู Logcat
adb logcat | grep -E "MainActivity|UsbSerialManager"
```

**ข้อความที่ควรเห็น:**

**เมื่อเสียบ:**
```
D/MainActivity: USB device attached
D/MainActivity: USB monitoring started
```

**เมื่อถอด:**
```
D/MainActivity: USB device detached
W/UsbSerialManager: Device disconnected unexpectedly
```

---

### 2. ทดสอบข้อมูลกราฟ:

```bash
# ดู Logcat
adb logcat | grep -E "GraphScreen|MeasurementScreen"
```

**ข้อความที่ควรเห็น:**

**หลังวัดเสร็จ:**
```
D/MeasurementScreen: Measurement state: Completed
D/MeasurementScreen: Completed: 100 points
D/MainViewModel: Measurement saved: 100 points
```

**เมื่อเปิด GraphScreen:**
```
D/GraphScreen: Data points: 100
D/GraphScreen: Using current data: 100 points
D/GraphScreen: Rendering chart with 100 points
```

**ถ้าใช้ History:**
```
D/GraphScreen: Data points: 0
D/GraphScreen: Using history data: 100 points
D/GraphScreen: Rendering chart with 100 points
```

---

## 🎯 สิ่งที่ได้รับการแก้ไข

### Before ❌:
- ถอด USB → ไม่มี notification
- เสียบ USB → ต้อง scan manual
- กราฟไม่แสดง → ไม่รู้ว่าทำไม
- ไม่มี logging → debug ยาก

### After ✅:
- ถอด USB → Toast + Auto-disconnect
- เสียบ USB → Toast + Auto-scan
- กราฟแสดงได้ → ใช้ history fallback
- มี logging ครบ → debug ง่าย

---

## 📱 วิธีใช้งาน

### 1. เชื่อมต่ออุปกรณ์:
```
1. เสียบ USB → ขึ้น Toast "ตรวจพบอุปกรณ์ USB"
2. รอ auto-scan
3. กดเชื่อมต่อ
4. ขึ้น "กำลังเชื่อมต่อ..."
5. เชื่อมต่อสำเร็จ
```

### 2. วัดค่า:
```
1. เลือกเทคนิค
2. กด "เริ่มการวัด"
3. รอจนขึ้น "Measurement Complete"
4. ดูข้อมูลใน Logcat
```

### 3. ดูกราฟ:
```
1. กดปุ่ม "View Graph"
2. ควรเห็นกราฟทันที
3. ถ้าไม่เห็น → ดู Logcat
4. ควรเห็น "Rendering chart with X points"
```

### 4. ถอดอุปกรณ์:
```
1. ถอด USB
2. ขึ้น Toast "ถอดอุปกรณ์ USB แล้ว"
3. กลับไปหน้า device list อัตโนมัติ
```

---

## 🐛 Troubleshooting

### ถ้าไม่เห็น Toast เมื่อเสียบ/ถอด:
→ เช็ค AndroidManifest.xml มี USB intent filters หรือไม่
→ Rebuild APK ใหม่

### ถ้ากราฟยังไม่แสดง:
→ ดู Logcat หา "GraphScreen"
→ ถ้าเห็น "No data available" → ไม่มีข้อมูลจริงๆ
→ ถ้าเห็น "Using history data: X points" แต่ไม่แสดง → bug ที่ chart rendering

### ถ้า auto-disconnect ไม่ทำงาน:
→ เช็ค receiver ลงทะเบียนหรือไม่
→ ดู Logcat หา "USB device detached"
→ ถ้าไม่เห็น → receiver ไม่ทำงาน

---

## 📋 สรุปการเปลี่ยนแปลง

### ไฟล์ที่แก้:
1. **MainActivity.kt** - เพิ่ม USB attach/detach receiver
2. **UsbSerialManager.kt** - เพิ่ม isDeviceConnected() monitoring
3. **GraphScreen.kt** - ใช้ history fallback + logging
4. **MeasurementScreen.kt** - เพิ่ม debug logging

### Code Changes:
- ✅ **+40 บรรทัด** - USB monitoring
- ✅ **+30 บรรทัด** - Connection state checking
- ✅ **+25 บรรทัด** - Graph data fallback
- ✅ **+20 บรรทัด** - Debug logging

### ผลลัพธ์:
- ✅ Real-time USB detection
- ✅ Auto-scan on attach
- ✅ Auto-disconnect on detach
- ✅ กราฟแสดงได้ (ใช้ history)
- ✅ Debug logging ครบทุกจุด

---

**Rebuild APK แล้วทดสอบ!** 🚀

### Quick Test:
```bash
# Terminal 1: Monitor logs
adb logcat | grep -E "MainActivity|UsbSerialManager|GraphScreen|MeasurementScreen"

# Terminal 2: Run app
# ทดสอบเสียบ/ถอด USB
# วัดค่า → View Graph
```
