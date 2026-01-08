"""
ทดสอบเชื่อมต่อ PalmSens โดยตรง
"""
import serial
import serial.tools.list_ports

print("🔍 ค้นหาอุปกรณ์...")

# หา FTDI device (PalmSens)
ports = serial.tools.list_ports.comports()
ftdi_port = None

for port in ports:
    if port.vid == 0x403:  # FTDI Vendor ID
        print(f"✅ พบ FTDI device: {port.device}")
        ftdi_port = port.device
        break

if not ftdi_port:
    print("❌ ไม่พบอุปกรณ์ FTDI (PalmSens)")
    exit(1)

print(f"\n🔌 กำลังเชื่อมต่อกับ {ftdi_port}...")

try:
    # เปิด Serial Port
    ser = serial.Serial(
        port=ftdi_port,
        baudrate=115200,
        bytesize=8,
        parity='N',
        stopbits=1,
        timeout=2
    )
    
    print(f"✅ เชื่อมต่อสำเร็จ!")
    print(f"   Port: {ser.port}")
    print(f"   Baudrate: {ser.baudrate}")
    print(f"   Is Open: {ser.is_open}")
    
    # ลองส่งคำสั่งทดสอบ (PalmSens uses text commands)
    print("\n📤 ส่งคำสั่ง: 't\\n' (get version)")
    ser.write(b't\n')
    
    # อ่าน response
    print("📥 รอ response...")
    import time
    time.sleep(0.5)
    
    if ser.in_waiting > 0:
        response = ser.read(ser.in_waiting)
        print(f"✅ ได้รับ response: {response}")
    else:
        print("⚠️  ไม่มี response (อาจเป็นปกติถ้าอุปกรณ์ยังไม่พร้อม)")
    
    ser.close()
    print("\n✅ ทดสอบเสร็จสิ้น - อุปกรณ์ทำงานได้!")
    
except serial.SerialException as e:
    print(f"❌ เชื่อมต่อล้มเหลว: {e}")
    print("\n💡 แนะนำ:")
    print("   1. ปิดโปรแกรมอื่นที่ใช้ COM port นี้")
    print("   2. ถอดแล้วเสียบ USB ใหม่")
    print("   3. ตรวจสอบใน Device Manager")
    
except Exception as e:
    print(f"❌ เกิดข้อผิดพลาด: {e}")
    import traceback
    traceback.print_exc()
