"""
Test PalmSens Device Discovery
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

from src.palmsens_connector import PalmSensConnector, PALMSENS_AVAILABLE

print("\n" + "=" * 60)
print("🔬 PalmSens Device Discovery Test")
print("=" * 60)
print(f"\nSDK Available: {PALMSENS_AVAILABLE}")

if PALMSENS_AVAILABLE:
    conn = PalmSensConnector()
    
    print("\n" + "-" * 60)
    devices = conn.discover_devices()
    print("-" * 60)
    
    if len(devices) > 0:
        print(f"\n✅ พบเครื่อง {len(devices)} เครื่อง")
        
        # ทดสอบเชื่อมต่อกับเครื่องแรก
        print("\n" + "-" * 60)
        print("ทดสอบเชื่อมต่อกับเครื่องแรก...")
        success = conn.connect(0)
        print("-" * 60)
        
        if success:
            print("\n✅ ทดสอบเชื่อมต่อสำเร็จ!")
            print(f"Connected to: {conn.instrument_id}")
        else:
            print("\n❌ ทดสอบเชื่อมต่อล้มเหลว")
    else:
        print("\n⚠️ ไม่พบเครื่อง PalmSens")
        print("\nแนวทางแก้ไข:")
        print("1. ตรวจสอบว่าเสียบ USB แล้ว")
        print("2. ติดตั้ง Driver แล้ว")
        print("3. เปิดเครื่อง PalmSens แล้ว")
        print("4. ลองใช้ซอฟต์แวร์ PalmSens ดูว่าเจออุปกรณ์หรือไม่")
else:
    print("\n❌ PalmSens SDK ไม่พร้อมใช้งาน")
    print("กำลังใช้ Mock mode")

print("\n" + "=" * 60)
