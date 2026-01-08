"""
Unit Tests for Data Processor
ไฟล์ทดสอบสำหรับ data_processor.py
"""

import unittest
import sys
import os
from datetime import datetime
import numpy as np

# เพิ่ม path ของ src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from data_processor import DataProcessor


class TestDataProcessor(unittest.TestCase):
    """Test cases สำหรับ DataProcessor"""
    
    def setUp(self):
        """เรียกก่อนแต่ละ test"""
        self.processor = DataProcessor()
        
        # สร้างข้อมูลทดสอบ
        self.test_data = []
        for i in range(100):
            self.test_data.append({
                'time': i * 0.1,
                'current': 1e-6 * (1 + 0.1 * np.sin(i * 0.1)),
                'timestamp': datetime.now()
            })
    
    def test_processor_initialization(self):
        """ทดสอบการสร้าง processor"""
        self.assertIsNotNone(self.processor)
        self.assertIsNone(self.processor.data)
        self.assertIsNone(self.processor.processed_data)
    
    def test_load_from_measurement(self):
        """ทดสอบการโหลดข้อมูลจาก measurement"""
        result = self.processor.load_from_measurement(self.test_data)
        self.assertTrue(result)
        self.assertIsNotNone(self.processor.data)
        self.assertEqual(len(self.processor.data), 100)
    
    def test_calculate_statistics(self):
        """ทดสอบการคำนวณสถิติ"""
        self.processor.load_from_measurement(self.test_data)
        stats = self.processor.calculate_statistics()
        
        self.assertIn('mean', stats)
        self.assertIn('std', stats)
        self.assertIn('min', stats)
        self.assertIn('max', stats)
        self.assertIn('median', stats)
        self.assertIn('count', stats)
        
        self.assertEqual(stats['count'], 100)
        self.assertGreater(stats['mean'], 0)
    
    def test_smooth_data(self):
        """ทดสอบการทำให้ข้อมูลเรียบ"""
        self.processor.load_from_measurement(self.test_data)
        result = self.processor.smooth_data(window_size=5)
        
        self.assertTrue(result)
        self.assertIsNotNone(self.processor.processed_data)
        self.assertIn('current_smoothed', self.processor.processed_data.columns)
    
    def test_detect_peaks(self):
        """ทดสอบการตรวจจับ peaks"""
        self.processor.load_from_measurement(self.test_data)
        peaks = self.processor.detect_peaks()
        
        self.assertIsInstance(peaks, list)
    
    def test_calculate_concentration(self):
        """ทดสอบการคำนวณความเข้มข้น"""
        current = 1e-6
        slope = 1e6
        intercept = 0.0
        
        conc = self.processor.calculate_concentration(current, slope, intercept)
        
        self.assertIsInstance(conc, float)
        self.assertEqual(conc, 1.0)  # 1e-6 * 1e6 + 0 = 1


if __name__ == '__main__':
    print("Running unit tests...")
    unittest.main(verbosity=2)
