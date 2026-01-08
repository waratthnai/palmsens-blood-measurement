"""
ทดสอบ PalmSensConnector หลังแก้ไข
"""
import sys
import os

# เพิ่ม path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.palmsens_connector import PalmSensConnector

print("=" * 60)
print("🧪 ทดสอบ PalmSensConnector (Auto FTDI Detection)")
print("=" * 60)

# สร้าง connector
connector = PalmSensConnector()

# ค้นหาอุปกรณ์
print("\n1️⃣ ค้นหาอุปกรณ์:")
devices = connector.discover_devices()

# เชื่อมต่อ (จะหา FTDI อัตโนมัติ)
print("\n2️⃣ เชื่อมต่อ (Auto FTDI):")
success = connector.connect()

if success:
    print("\n✅ สำเร็จ!")
    print(f"   Connected: {connector.is_connected}")
    print(f"   Device: {connector.instrument_id}")
    
    # ทดสอบ get_device_info
    info = connector.get_device_info()
    print(f"\n3️⃣ Device Info:")
    print(f"   {info}")
    
    # ตัดการเชื่อมต่อ
    print(f"\n4️⃣ ตัดการเชื่อมต่อ:")
    connector.disconnect()
    print(f"   Connected: {connector.is_connected}")
else:
    print("\n❌ เชื่อมต่อล้มเหลว")

print("\n" + "=" * 60)
