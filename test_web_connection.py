"""
ทดสอบ API Connect โดยตรง
"""
import sys
import os

# เพิ่ม path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("="*60)
print("🧪 ทดสอบ Web App Connection")
print("="*60)
print()

# Import connector
print("1️⃣ Import PalmSensConnector...")
try:
    from src.palmsens_connector import PalmSensConnector
    print("   ✅ Import สำเร็จ")
except Exception as e:
    print(f"   ❌ Import ล้มเหลว: {e}")
    exit(1)

print()

# สร้าง connector
print("2️⃣ สร้าง PalmSensConnector...")
try:
    connector = PalmSensConnector()
    print("   ✅ สร้าง connector สำเร็จ")
except Exception as e:
    print(f"   ❌ สร้าง connector ล้มเหลว: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

print()

# ค้นหาอุปกรณ์
print("3️⃣ ค้นหาอุปกรณ์...")
try:
    devices = connector.discover_devices()
    print(f"   ✅ พบอุปกรณ์: {len(devices)} อุปกรณ์")
except Exception as e:
    print(f"   ❌ ค้นหาล้มเหลว: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

print()

# เชื่อมต่อ
print("4️⃣ เชื่อมต่อกับอุปกรณ์...")
try:
    success = connector.connect()
    print(f"   📊 ผลการเชื่อมต่อ: {success}")
    
    if success:
        print(f"   ✅ เชื่อมต่อสำเร็จ!")
        print(f"   📱 Connected: {connector.is_connected}")
        print(f"   🔧 Device: {connector.instrument_id}")
        
        # Get device info
        info = connector.get_device_info()
        print(f"   📋 Device Info:")
        for key, value in info.items():
            print(f"      • {key}: {value}")
        
        # Disconnect
        print()
        print("5️⃣ ตัดการเชื่อมต่อ...")
        connector.disconnect()
        print(f"   ✅ ตัดการเชื่อมต่อแล้ว")
    else:
        print(f"   ❌ เชื่อมต่อล้มเหลว!")
        print(f"   💡 เหตุผล:")
        print(f"      • ไม่พบอุปกรณ์ PalmSens (FTDI)")
        print(f"      • หรืออุปกรณ์ไม่พร้อมใช้งาน")
        
except Exception as e:
    print(f"   ❌ เกิดข้อผิดพลาด: {e}")
    import traceback
    traceback.print_exc()

print()
print("="*60)
