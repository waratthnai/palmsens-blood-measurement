"""
Unit Tests for Measurement Controller (with Mock)
ไฟล์ทดสอบสำหรับ measurement.py โดยใช้ Mock
"""

import unittest
import sys
import os

# เพิ่ม path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tests'))

from mock_palmsens import MockPalmSensConnector, MockMeasurementController


class TestMeasurementController(unittest.TestCase):
    """Test cases สำหรับ MeasurementController (Mock)"""
    
    def setUp(self):
        """เรียกก่อนแต่ละ test"""
        self.connector = MockPalmSensConnector()
        self.connector.connect(0)
        self.controller = MockMeasurementController(self.connector)
    
    def tearDown(self):
        """เรียกหลังแต่ละ test"""
        if self.connector.is_connected:
            self.connector.disconnect()
    
    def test_controller_initialization(self):
        """ทดสอบการสร้าง controller"""
        self.assertIsNotNone(self.controller)
        self.assertEqual(len(self.controller.measurement_data), 0)
        self.assertFalse(self.controller.is_measuring)
    
    def test_setup_chronoamperometry(self):
        """ทดสอบการตั้งค่า chronoamperometry"""
        method = self.controller.setup_chronoamperometry(
            potential=0.5,
            duration=10.0,
            interval=0.1
        )
        
        self.assertIsNotNone(method)
        self.assertEqual(method['type'], 'chronoamperometry')
        self.assertEqual(method['potential'], 0.5)
        self.assertEqual(method['duration'], 10.0)
        self.assertEqual(method['interval'], 0.1)
    
    def test_setup_cyclic_voltammetry(self):
        """ทดสอบการตั้งค่า cyclic voltammetry"""
        method = self.controller.setup_cyclic_voltammetry(
            begin_potential=-0.5,
            end_potential=0.5,
            scan_rate=0.1,
            num_cycles=1
        )
        
        self.assertIsNotNone(method)
        self.assertEqual(method['type'], 'cyclic_voltammetry')
        self.assertEqual(method['begin_potential'], -0.5)
        self.assertEqual(method['end_potential'], 0.5)
    
    def test_run_measurement(self):
        """ทดสอบการวัดค่า"""
        method = self.controller.setup_chronoamperometry(
            potential=0.5,
            duration=2.0,
            interval=0.1
        )
        
        result = self.controller.run_measurement(method)
        
        self.assertTrue(result)
        self.assertFalse(self.controller.is_measuring)
        self.assertGreater(len(self.controller.measurement_data), 0)
    
    def test_get_measurement_data(self):
        """ทดสอบการดึงข้อมูลการวัด"""
        method = self.controller.setup_chronoamperometry(
            potential=0.5,
            duration=1.0,
            interval=0.1
        )
        
        self.controller.run_measurement(method)
        data = self.controller.get_measurement_data()
        
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)
        
        # ตรวจสอบโครงสร้างข้อมูล
        first_point = data[0]
        self.assertIn('time', first_point)
        self.assertIn('current', first_point)
        self.assertIn('timestamp', first_point)
    
    def test_save_data(self):
        """ทดสอบการบันทึกข้อมูล"""
        method = self.controller.setup_chronoamperometry(
            potential=0.5,
            duration=1.0,
            interval=0.1
        )
        
        self.controller.run_measurement(method)
        
        # ลองบันทึก
        result = self.controller.save_data('data/test_mock_data.csv')
        self.assertTrue(result)
        
        # ตรวจสอบว่าไฟล์ถูกสร้าง
        import os
        self.assertTrue(os.path.exists('data/test_mock_data.csv'))
        
        # ลบไฟล์ทดสอบ
        os.remove('data/test_mock_data.csv')


if __name__ == '__main__':
    print("Running measurement tests with Mock...")
    unittest.main(verbosity=2)
