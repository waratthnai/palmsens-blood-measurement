"""
เช็คอุปกรณ์ USB Serial ที่เชื่อมต่ออยู่
"""
import serial.tools.list_ports

print("=" * 60)
print("🔍 กำลังค้นหาอุปกรณ์ USB Serial...")
print("=" * 60)

ports = serial.tools.list_ports.comports()

if ports:
    print(f"\n✅ พบอุปกรณ์ {len(ports)} อุปกรณ์:\n")
    
    for i, port in enumerate(ports, 1):
        print(f"{i}. {port.description}")
        print(f"   📍 Port: {port.device}")
        print(f"   🏭 Manufacturer: {port.manufacturer or 'N/A'}")
        print(f"   🔢 Serial Number: {port.serial_number or 'N/A'}")
        
        if port.vid and port.pid:
            print(f"   🆔 VID:PID: {hex(port.vid)}:{hex(port.pid)}")
        else:
            print(f"   🆔 VID:PID: N/A")
        
        # เช็คว่าเป็น PalmSens หรือไม่
        if port.manufacturer and 'palmsens' in port.manufacturer.lower():
            print(f"   ⭐ นี่คือ PalmSens Device!")
        elif port.description and 'palmsens' in port.description.lower():
            print(f"   ⭐ นี่คือ PalmSens Device!")
        
        print()
else:
    print("\n❌ ไม่พบอุปกรณ์ USB Serial\n")
    print("💡 กรุณาตรวจสอบ:")
    print("   1. เสียบอุปกรณ์ PalmSens เข้ากับ USB port")
    print("   2. ติดตั้ง USB Driver แล้ว (ถ้าจำเป็น)")
    print("   3. อุปกรณ์เปิดใช้งานอยู่")
    print("   4. ลองถอดแล้วเสียบใหม่")
    print()

print("=" * 60)
print("ℹ️  หมายเหตุ:")
print("   - Windows ไม่ต้องขอสิทธิ์แบบ Android (ใช้ได้เลย)")
print("   - ถ้าไม่เจออุปกรณ์ → ตรวจสอบ Device Manager")
print("   - ถ้าเห็น 'USB Serial Device' → Driver ติดตั้งแล้ว")
print("=" * 60)
