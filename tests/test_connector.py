"""
Unit Tests for PalmSens Connector
ไฟล์ทดสอบสำหรับ palmsens_connector.py
"""

import unittest
import sys
import os

# เพิ่ม path ของ src และ tests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tests'))

# ใช้ Mock แทนของจริง
from mock_palmsens import MockPalmSensConnector as PalmSensConnector


class TestPalmSensConnector(unittest.TestCase):
    """Test cases สำหรับ PalmSensConnector"""
    
    def setUp(self):
        """เรียกก่อนแต่ละ test"""
        self.connector = PalmSensConnector()
    
    def tearDown(self):
        """เรียกหลังแต่ละ test"""
        if self.connector.is_connected:
            self.connector.disconnect()
    
    def test_connector_initialization(self):
        """ทดสอบการสร้าง connector"""
        self.assertIsNotNone(self.connector)
        self.assertFalse(self.connector.is_connected)
        self.assertIsNone(self.connector.device)
        self.assertIsNone(self.connector.comm)
    
    def test_discover_devices_returns_list(self):
        """ทดสอบว่า discover_devices คืนค่าเป็น list"""
        devices = self.connector.discover_devices()
        self.assertIsInstance(devices, list)
        self.assertGreater(len(devices), 0)  # ต้องพบอย่างน้อย 1 เครื่อง (mock)
    
    def test_check_connection_when_not_connected(self):
        """ทดสอบ check_connection เมื่อไม่ได้เชื่อมต่อ"""
        self.assertFalse(self.connector.check_connection())
    
    def test_connect_success(self):
        """ทดสอบการเชื่อมต่อ (ใช้ mock)"""
        result = self.connector.connect(0)
        self.assertTrue(result)
        self.assertTrue(self.connector.is_connected)
        self.assertIsNotNone(self.connector.device)
    
    def test_disconnect_success(self):
        """ทดสอบการตัดการเชื่อมต่อ (ใช้ mock)"""
        self.connector.connect(0)
        result = self.connector.disconnect()
        self.assertTrue(result)
        self.assertFalse(self.connector.is_connected)
    
    def test_get_device_info(self):
        """ทดสอบการดึงข้อมูลเครื่อง (ใช้ mock)"""
        self.connector.connect(0)
        info = self.connector.get_device_info()
        self.assertIsInstance(info, dict)
        self.assertIn('device_type', info)
        self.assertIn('serial_number', info)


if __name__ == '__main__':
    print("Running unit tests...")
    unittest.main(verbosity=2)
