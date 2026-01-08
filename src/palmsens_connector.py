"""
PalmSens Connector Module
โมดูลสำหรับเชื่อมต่อและควบคุมเครื่อง PalmSens
รองรับทั้ง PyPalmSens และ Mock mode
"""

import sys
import os
from typing import Optional, List

# ตรวจสอบว่าต้องการใช้ Mock mode หรือไม่
FORCE_MOCK_MODE = False  # ปิด Mock Mode - ใช้อุปกรณ์จริงเท่านั้น
PALMSENS_AVAILABLE = True  # ใช้ Serial Port เสมอ
PALMSENS_SDK_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "lib", "palmsens")

if not FORCE_MOCK_MODE:
    # ใช้ Serial Port Communication (EmStat Pico Protocol)
    # SDK v5.9 ใช้ source code แทน compiled DLL
    # ดังนั้นเราจะใช้ Serial Communication Protocol โดยตรง
    print("✅ ใช้ USB Serial Communication (EmStat Pico Protocol)")
    PALMSENS_AVAILABLE = True


class PalmSensConnector:
    """
    คลาสสำหรับจัดการการเชื่อมต่อกับเครื่อง PalmSens
    """
    
    def __init__(self):
        """เริ่มต้น connector"""
        self.device = None
        self.instrument_id = None
        self.is_connected: bool = False
        
    def discover_devices(self) -> List[str]:
        """
        ค้นหาเครื่อง PalmSens หรือ Serial Device ที่เชื่อมต่ออยู่
        
        Returns:
            List[str]: รายการชื่อเครื่องที่พบ
        """
        try:
            print("🔍 กำลังค้นหาอุปกรณ์ Serial (USB)...")
            
            # ใช้ serial port detection
            import serial.tools.list_ports
            
            ports = serial.tools.list_ports.comports()
            device_list = []
            
            if len(ports) > 0:
                print(f"✅ พบอุปกรณ์ Serial {len(ports)} อุปกรณ์:")
                for i, port in enumerate(ports):
                    device_name = f"{port.description} ({port.device})"
                    print(f"  {i+1}. {device_name}")
                    print(f"      Manufacturer: {port.manufacturer}")
                    if port.vid and port.pid:
                        print(f"      VID:PID: {hex(port.vid)}:{hex(port.pid)}")
                    device_list.append(device_name)
            else:
                print("❌ ไม่พบอุปกรณ์ Serial")
                print("กรุณา:")
                print("  1. เสียบอุปกรณ์ PalmSens ผ่าน USB")
                print("  2. ตรวจสอบว่าได้ติดตั้ง Driver แล้ว")
                print("  3. ตรวจสอบสิทธิ์การเข้าถึง USB")
                
            return device_list
            
        except ImportError:
            print("❌ ต้องติดตั้ง pyserial: pip install pyserial")
            return []
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการค้นหาเครื่อง: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def connect(self, device_index: int = 0) -> bool:
        """
        เชื่อมต่อกับเครื่อง PalmSens หรือ Serial Device
        
        Args:
            device_index: ลำดับของเครื่องที่ต้องการเชื่อมต่อ (เริ่มจาก 0)
                         ถ้าเป็น 0 จะหา FTDI device (PalmSens) อัตโนมัติ
            
        Returns:
            bool: True ถ้าเชื่อมต่อสำเร็จ
        """
        try:
            import serial
            import serial.tools.list_ports
            
            print(f"🔌 กำลังเชื่อมต่อกับอุปกรณ์...")
            
            # ค้นหาอุปกรณ์ Serial
            ports = list(serial.tools.list_ports.comports())
            
            if len(ports) == 0:
                print("❌ ไม่พบอุปกรณ์ Serial")
                print("กรุณาเสียบอุปกรณ์ PalmSens ผ่าน USB")
                return False
            
            # ถ้า device_index = 0 ให้หา FTDI device อัตโนมัติ
            port_info = None
            if device_index == 0:
                # หา FTDI chip (PalmSens ใช้ FTDI)
                for port in ports:
                    if port.vid == 0x403:  # FTDI Vendor ID
                        port_info = port
                        print(f"🎯 พบ FTDI device (PalmSens): {port.device}")
                        break
                
                # ถ้าไม่เจอ FTDI ให้ใช้อุปกรณ์แรกที่ไม่ใช่ Bluetooth
                if port_info is None:
                    for port in ports:
                        if 'bluetooth' not in port.description.lower():
                            port_info = port
                            print(f"⚠️  ไม่เจอ FTDI, ใช้อุปกรณ์: {port.device}")
                            break
            else:
                # ใช้ index ที่ระบุ
                if device_index >= len(ports):
                    print(f"❌ ไม่มีอุปกรณ์ที่ index {device_index}")
                    print(f"มีอุปกรณ์ทั้งหมด {len(ports)} อุปกรณ์")
                    return False
                port_info = ports[device_index]
            
            if port_info is None:
                print("❌ ไม่พบอุปกรณ์ที่เหมาะสม")
                return False
            
            # เปิด Serial Port (PalmSens ใช้ 115200 baud)
            self.device = serial.Serial(
                port=port_info.device,
                baudrate=115200,  # PalmSens baudrate
                timeout=1
            )
            
            self.instrument_id = f"{port_info.description} ({port_info.device})"
            self.is_connected = True
            
            print(f"✅ เชื่อมต่อสำเร็จกับ: {self.instrument_id}")
            print(f"   Port: {port_info.device}")
            print(f"   Manufacturer: {port_info.manufacturer}")
            if port_info.serial_number:
                print(f"   Serial Number: {port_info.serial_number}")
            
            return True
            
        except ImportError:
            print("❌ ต้องติดตั้ง pyserial: pip install pyserial")
            return False
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการเชื่อมต่อ: {e}")
            import traceback
            traceback.print_exc()
            self.is_connected = False
            return False
    
    def disconnect(self) -> bool:
        """
        ตัดการเชื่อมต่อกับเครื่อง
        
        Returns:
            bool: True ถ้าตัดการเชื่อมต่อสำเร็จ
        """
        try:
            if self.device is not None:
                print("🔌 กำลังตัดการเชื่อมต่อ...")
                # PyPalmSens disconnect อัตโนมัติเมื่อ object ถูกลบ
                self.device = None
                self.instrument_id = None
                self.is_connected = False
                print("✅ ตัดการเชื่อมต่อสำเร็จ")
                return True
            else:
                print("⚠️ ไม่ได้เชื่อมต่ออยู่")
                return False
                
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการตัดการเชื่อมต่อ: {e}")
            return False
    
    def get_device_info(self) -> dict:
        """
        ดึงข้อมูลของเครื่อง
        
        Returns:
            dict: ข้อมูลเครื่อง
        """
        if not self.is_connected or self.device is None:
            print("⚠️ ไม่ได้เชื่อมต่อกับเครื่อง")
            return {}
        
        try:
            # Serial Device (Real PalmSens)
            info = {
                "device_type": "PalmSens Device",
                "serial_number": getattr(self.device, 'name', self.instrument_id),
                "firmware_version": "N/A",
                "connection_type": "USB Serial",
                "baudrate": getattr(self.device, 'baudrate', 115200)
            }
            
            print("\n📊 ข้อมูลเครื่อง:")
            print(f"  ประเภท: {info['device_type']}")
            print(f"  อุปกรณ์: {info['serial_number']}")
            print(f"  Baudrate: {info['baudrate']}")
            print(f"  ประเภทการเชื่อมต่อ: {info['connection_type']}")
            print()
            
            return info
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการดึงข้อมูล: {e}")
            return {
                "device_type": "PalmSens Device",
                "serial_number": "Unknown",
                "firmware_version": "N/A",
                "connection_type": "USB Serial"
            }
    
    def check_connection(self) -> bool:
        """
        ตรวจสอบสถานะการเชื่อมต่อ
        
        Returns:
            bool: True ถ้ายังเชื่อมต่ออยู่
        """
        return self.is_connected and self.device is not None


# ฟังก์ชันทดสอบ
def test_connection():
    """ฟังก์ชันทดสอบการเชื่อมต่อ"""
    print("=" * 60)
    print("🧪 ทดสอบการเชื่อมต่อกับ PalmSens")
    print("=" * 60)
    
    connector = PalmSensConnector()
    
    # ค้นหาเครื่อง
    devices = connector.discover_devices()
    
    if len(devices) > 0:
        # เชื่อมต่อกับเครื่องแรก
        if connector.connect(0):
            print("\n✅ ทดสอบการเชื่อมต่อสำเร็จ!")
            
            # รอสักครู่
            import time
            print("\nรอ 2 วินาที...")
            time.sleep(2)
            
            # ตัดการเชื่อมต่อ
            connector.disconnect()
        else:
            print("\n❌ ทดสอบการเชื่อมต่อล้มเหลว")
    else:
        print("\n⚠️ ไม่สามารถทดสอบได้เนื่องจากไม่พบเครื่อง")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    # รันฟังก์ชันทดสอบเมื่อรันไฟล์นี้โดยตรง
    test_connection()
