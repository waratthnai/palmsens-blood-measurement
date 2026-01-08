"""
Mock Objects for Testing without PalmSens Device
วัตถุจำลองสำหรับทดสอบโดยไม่ต้องมีเครื่อง PalmSens
"""

from datetime import datetime
import numpy as np


class MockDevice:
    """Mock PalmSens Device"""
    
    def __init__(self):
        self.DeviceType = "MockEmstatPico"
        self.SerialNumber = "MOCK12345"
        self.FirmwareVersion = "1.0.0"
        self._is_connected = False
    
    def Disconnect(self):
        """Mock disconnect"""
        self._is_connected = False
        return True


class MockDiscoveredDevice:
    """Mock Discovered Device"""
    
    def __init__(self):
        self.DeviceType = "EmstatPico"
        self.DeviceName = "Mock Device 001"
    
    def Connect(self):
        """Mock connect"""
        device = MockDevice()
        device._is_connected = True
        return device


class MockDiscoveredDevices:
    """Mock Discovered Devices Collection"""
    
    def __init__(self, count=1):
        self._devices = [MockDiscoveredDevice() for _ in range(count)]
        self.Count = count
    
    def __getitem__(self, index):
        return self._devices[index]


class MockComm:
    """Mock Communication Object"""
    
    def __init__(self, device):
        self.device = device


class MockPalmSensConnector:
    """
    Mock PalmSens Connector สำหรับทดสอบ
    ใช้แทน PalmSensConnector ตัวจริง
    """
    
    def __init__(self):
        self.device = None
        self.comm = None
        self.is_connected = False
        self._mock_devices = MockDiscoveredDevices(count=1)
    
    def discover_devices(self):
        """Mock discover devices"""
        print("🔍 [MOCK] กำลังค้นหาเครื่อง PalmSens...")
        print(f"✅ [MOCK] พบเครื่อง {self._mock_devices.Count} เครื่อง:")
        
        devices = []
        for i in range(self._mock_devices.Count):
            device_info = self._mock_devices[i]
            device_name = f"{device_info.DeviceType} - {device_info.DeviceName}"
            print(f"  {i+1}. {device_name}")
            devices.append(device_name)
        
        return devices
    
    def connect(self, device_index=0):
        """Mock connect"""
        print(f"🔌 [MOCK] กำลังเชื่อมต่อกับเครื่อง (index: {device_index})...")
        
        if device_index >= self._mock_devices.Count:
            print(f"❌ [MOCK] ไม่มีเครื่องที่ index {device_index}")
            return False
        
        selected_device = self._mock_devices[device_index]
        self.device = selected_device.Connect()
        self.comm = MockComm(self.device)
        self.is_connected = True
        
        print(f"✅ [MOCK] เชื่อมต่อสำเร็จกับ: {selected_device.DeviceType} - {selected_device.DeviceName}")
        self.get_device_info()
        
        return True
    
    def disconnect(self):
        """Mock disconnect"""
        if self.device is not None:
            print("🔌 [MOCK] กำลังตัดการเชื่อมต่อ...")
            self.device.Disconnect()
            self.device = None
            self.comm = None
            self.is_connected = False
            print("✅ [MOCK] ตัดการเชื่อมต่อสำเร็จ")
            return True
        else:
            print("⚠️ [MOCK] ไม่ได้เชื่อมต่ออยู่")
            return False
    
    def get_device_info(self):
        """Mock get device info"""
        if not self.is_connected or self.device is None:
            print("⚠️ [MOCK] ไม่ได้เชื่อมต่อกับเครื่อง")
            return {}
        
        info = {
            "device_type": str(self.device.DeviceType),
            "serial_number": str(self.device.SerialNumber),
            "firmware_version": str(self.device.FirmwareVersion),
        }
        
        print("\n📊 [MOCK] ข้อมูลเครื่อง:")
        print(f"  ประเภท: {info['device_type']}")
        print(f"  Serial Number: {info['serial_number']}")
        print(f"  Firmware Version: {info['firmware_version']}")
        print()
        
        return info
    
    def check_connection(self):
        """Mock check connection"""
        return self.is_connected and self.device is not None


class MockMeasurementController:
    """
    Mock Measurement Controller สำหรับทดสอบ
    สร้างข้อมูลจำลอง
    """
    
    def __init__(self, connector):
        self.connector = connector
        self.measurement_data = []
        self.is_measuring = False
    
    def setup_chronoamperometry(self, potential=0.5, duration=10.0, interval=0.1):
        """Mock setup chronoamperometry"""
        print(f"⚙️ [MOCK] ตั้งค่า Chronoamperometry:")
        print(f"  - แรงดัน: {potential} V")
        print(f"  - ระยะเวลา: {duration} วินาที")
        print(f"  - ช่วงเวลาแต่ละจุด: {interval} วินาที")
        print("✅ [MOCK] ตั้งค่าสำเร็จ")
        
        return {
            'type': 'chronoamperometry',
            'potential': potential,
            'duration': duration,
            'interval': interval
        }
    
    def setup_cyclic_voltammetry(self, begin_potential=-0.5, end_potential=0.5, 
                                 scan_rate=0.1, num_cycles=1):
        """Mock setup cyclic voltammetry"""
        print(f"⚙️ [MOCK] ตั้งค่า Cyclic Voltammetry:")
        print(f"  - แรงดันเริ่ม: {begin_potential} V")
        print(f"  - แรงดันสิ้นสุด: {end_potential} V")
        print(f"  - Scan Rate: {scan_rate} V/s")
        print(f"  - จำนวนรอบ: {num_cycles}")
        print("✅ [MOCK] ตั้งค่าสำเร็จ")
        
        return {
            'type': 'cyclic_voltammetry',
            'begin_potential': begin_potential,
            'end_potential': end_potential,
            'scan_rate': scan_rate,
            'num_cycles': num_cycles
        }
    
    def run_measurement(self, method):
        """Mock run measurement - สร้างข้อมูลจำลอง"""
        if not self.connector.is_connected:
            print("❌ [MOCK] ไม่ได้เชื่อมต่อกับเครื่อง")
            return False
        
        print("\n🔬 [MOCK] เริ่มการวัดค่า...")
        self.is_measuring = True
        self.measurement_data = []
        
        # สร้างข้อมูลจำลอง
        if method['type'] == 'chronoamperometry':
            num_points = int(method['duration'] / method['interval'])
            
            for i in range(num_points):
                time_val = i * method['interval']
                # สร้างกระแสจำลอง (มี noise เล็กน้อย)
                base_current = 1e-6 * (1 + 0.1 * np.sin(time_val * 0.5))
                noise = np.random.normal(0, 1e-8)
                current_val = base_current + noise
                
                data_point = {
                    'time': time_val,
                    'current': current_val,
                    'timestamp': datetime.now()
                }
                self.measurement_data.append(data_point)
                
                # แสดงความคืบหน้า
                if (i + 1) % 10 == 0:
                    print(f"📊 [MOCK] ได้รับข้อมูล: {len(self.measurement_data)} จุด", end='\r')
        
        self.is_measuring = False
        print(f"\n✅ [MOCK] การวัดเสร็จสิ้น - ได้รับข้อมูลทั้งหมด {len(self.measurement_data)} จุด")
        
        return True
    
    def get_measurement_data(self):
        """Get mock measurement data"""
        return self.measurement_data
    
    def save_data(self, filename=None):
        """Mock save data"""
        if len(self.measurement_data) == 0:
            print("⚠️ [MOCK] ไม่มีข้อมูลให้บันทึก")
            return False
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"data/mock_measurement_{timestamp}.csv"
        
        # เขียนไฟล์จริง
        import os
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        with open(filename, 'w') as f:
            f.write("Time (s),Current (A),Timestamp\n")
            for data in self.measurement_data:
                f.write(f"{data['time']},{data['current']},{data['timestamp']}\n")
        
        print(f"✅ [MOCK] บันทึกข้อมูลที่: {filename}")
        return True


# ฟังก์ชันสำหรับทดสอบ
def test_mock_system():
    """ทดสอบระบบ Mock"""
    print("=" * 70)
    print("🧪 ทดสอบระบบ Mock (ไม่ต้องมีเครื่อง PalmSens)")
    print("=" * 70)
    print()
    
    # ทดสอบ Connector
    print("1️⃣ ทดสอบ Mock Connector")
    print("-" * 70)
    connector = MockPalmSensConnector()
    
    # ค้นหาเครื่อง
    devices = connector.discover_devices()
    print()
    
    # เชื่อมต่อ
    if connector.connect(0):
        print()
        
        # ทดสอบ Measurement
        print("2️⃣ ทดสอบ Mock Measurement")
        print("-" * 70)
        controller = MockMeasurementController(connector)
        
        # ตั้งค่าและวัด
        method = controller.setup_chronoamperometry(
            potential=0.5,
            duration=5.0,
            interval=0.1
        )
        
        print()
        controller.run_measurement(method)
        
        # แสดงข้อมูลบางส่วน
        print()
        print("3️⃣ ตัวอย่างข้อมูลที่ได้")
        print("-" * 70)
        data = controller.get_measurement_data()
        print(f"📊 ข้อมูลที่ได้รับ (แสดง 5 จุดแรก):")
        for i, point in enumerate(data[:5]):
            print(f"  {i+1}. เวลา: {point['time']:.3f} s, กระแส: {point['current']:.6e} A")
        
        # บันทึก
        print()
        controller.save_data()
        
        # ตัดการเชื่อมต่อ
        print()
        connector.disconnect()
    
    print()
    print("=" * 70)
    print("✅ ทดสอบ Mock System สำเร็จ!")
    print("=" * 70)


if __name__ == "__main__":
    test_mock_system()
