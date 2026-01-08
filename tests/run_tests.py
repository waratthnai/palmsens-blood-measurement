"""
Test Runner
รันทดสอบทั้งหมด (ใช้ Mock - ไม่ต้องมีเครื่อง PalmSens)
"""

import unittest
import sys
import os

# เพิ่ม path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Import test modules
from tests import test_connector, test_data_processor, test_measurement


def run_all_tests():
    """รันทดสอบทั้งหมด"""
    
    print("=" * 70)
    print("Running All Tests (with Mock - No PalmSens Device Required)")
    print("=" * 70)
    print()
    
    # สร้าง test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # เพิ่ม tests
    suite.addTests(loader.loadTestsFromModule(test_connector))
    suite.addTests(loader.loadTestsFromModule(test_measurement))
    suite.addTests(loader.loadTestsFromModule(test_data_processor))
    
    # รัน tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # สรุปผล
    print()
    print("=" * 70)
    print("Test Summary")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print()
    
    if result.wasSuccessful():
        print("✅ All tests passed!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1


if __name__ == '__main__':
    exit_code = run_all_tests()
    sys.exit(exit_code)
