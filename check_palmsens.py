"""
สคริปต์ตรวจสอบว่าระบบ Plug เข้ากับ PalmSens SDK แล้วหรือยัง
"""

import sys
sys.path.insert(0, 'src')

print("=" * 60)
print("🔍 ตรวจสอบการเชื่อมต่อกับ PalmSens SDK")
print("=" * 60)
print()

# 1. ตรวจสอบ PyPalmSens
print("1️⃣ ตรวจสอบ PyPalmSens Package:")
try:
    import pypalmsens
    print(f"   ✅ PyPalmSens ติดตั้งแล้ว")
    print(f"   📦 SDK Version: {pypalmsens.__sdk_version__}")
    print(f"   📦 Package Version: {pypalmsens.__version__}")
    print()
except ImportError as e:
    print(f"   ❌ PyPalmSens ไม่พร้อมใช้งาน: {e}")
    print()

# 2. ตรวจสอบ API ที่มี
print("2️⃣ ตรวจสอบ Techniques ที่รองรับ:")
try:
    techniques = [
        'ChronoAmperometry',
        'CyclicVoltammetry',
        'LinearSweepVoltammetry',
        'DifferentialPulseVoltammetry',
        'SquareWaveVoltammetry',
        'NormalPulseVoltammetry',
        'ACVoltammetry',
        'OpenCircuitPotentiometry',
        'FastAmperometry',
        'ElectrochemicalImpedanceSpectroscopy'
    ]
    
    for tech in techniques:
        if hasattr(pypalmsens, tech):
            print(f"   ✅ {tech}")
        else:
            print(f"   ❌ {tech}")
    print()
except Exception as e:
    print(f"   ❌ เกิดข้อผิดพลาด: {e}")
    print()

# 3. ตรวจสอบการค้นหาเครื่อง
print("3️⃣ ค้นหาเครื่อง PalmSens:")
try:
    devices = pypalmsens.discover()
    if len(devices) > 0:
        print(f"   ✅ พบเครื่อง {len(devices)} เครื่อง:")
        for i, dev in enumerate(devices):
            print(f"      {i+1}. {dev}")
    else:
        print(f"   ⚠️ ไม่พบเครื่อง (ปกติถ้ายังไม่ได้เสียบ)")
    print()
except Exception as e:
    print(f"   ❌ เกิดข้อผิดพลาด: {e}")
    print()

# 4. ตรวจสอบ PalmSens Connector
print("4️⃣ ตรวจสอบ PalmSens Connector:")
try:
    from palmsens_connector import PalmSensConnector, PALMSENS_AVAILABLE
    
    print(f"   ✅ import สำเร็จ")
    print(f"   📡 PALMSENS_AVAILABLE: {PALMSENS_AVAILABLE}")
    
    connector = PalmSensConnector()
    print(f"   ✅ สร้าง connector object สำเร็จ")
    
    devices = connector.discover_devices()
    print(f"   📟 พบเครื่อง: {len(devices)} เครื่อง")
    print()
except Exception as e:
    print(f"   ❌ เกิดข้อผิดพลาด: {e}")
    import traceback
    traceback.print_exc()
    print()

# 5. สรุป
print("=" * 60)
print("📊 สรุป:")
print("=" * 60)
if PALMSENS_AVAILABLE:
    print("✅ ระบบ Plug เข้ากับ PalmSens SDK แล้ว!")
    print()
    print("📋 ถัดไป:")
    print("   1. เสียบเครื่อง PalmSens เข้า USB")
    print("   2. รัน: python src\\gui.py")
    print("   3. ระบบจะตรวจจับเครื่องจริงอัตโนมัติ")
else:
    print("❌ ระบบยังไม่ได้ Plug เข้ากับ SDK")
    print()
    print("📋 แก้ไข:")
    print("   pip install pypalmsens")
print("=" * 60)
