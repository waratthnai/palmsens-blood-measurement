"""
Data Processor Module
โมดูลสำหรับประมวลผลข้อมูลการวัด
"""

import numpy as np
import pandas as pd
from typing import List, Dict, Optional, Tuple
from datetime import datetime
import matplotlib.pyplot as plt
import os


class DataProcessor:
    """คลาสสำหรับประมวลผลข้อมูล"""
    
    def __init__(self):
        """เริ่มต้น processor"""
        self.data = None
        self.processed_data = None
        
    def load_from_measurement(self, measurement_data: List[dict]) -> bool:
        """
        โหลดข้อมูลจากการวัด
        
        Args:
            measurement_data: ข้อมูลจาก MeasurementController
            
        Returns:
            bool: True ถ้าโหลดสำเร็จ
        """
        try:
            if len(measurement_data) == 0:
                print("⚠️ ไม่มีข้อมูล")
                return False
            
            # แปลงเป็น DataFrame
            self.data = pd.DataFrame(measurement_data)
            print(f"✅ โหลดข้อมูล {len(self.data)} จุด")
            return True
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการโหลด: {e}")
            return False
    
    def load_from_file(self, filename: str) -> bool:
        """
        โหลดข้อมูลจากไฟล์ CSV
        
        Args:
            filename: ชื่อไฟล์
            
        Returns:
            bool: True ถ้าโหลดสำเร็จ
        """
        try:
            self.data = pd.read_csv(filename)
            print(f"✅ โหลดข้อมูลจาก {filename}")
            print(f"   จำนวน: {len(self.data)} จุด")
            return True
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการโหลด: {e}")
            return False
    
    def calculate_statistics(self) -> Dict:
        """
        คำนวณค่าสถิติของข้อมูล
        
        Returns:
            Dict: ค่าสถิติต่าง ๆ
        """
        if self.data is None or len(self.data) == 0:
            print("⚠️ ไม่มีข้อมูล")
            return {}
        
        try:
            current_col = 'current' if 'current' in self.data.columns else self.data.columns[1]
            
            stats = {
                'mean': self.data[current_col].mean(),
                'std': self.data[current_col].std(),
                'min': self.data[current_col].min(),
                'max': self.data[current_col].max(),
                'median': self.data[current_col].median(),
                'count': len(self.data)
            }
            
            print("\n📊 สถิติข้อมูล:")
            print(f"  ค่าเฉลี่ย: {stats['mean']:.6e} A")
            print(f"  ส่วนเบี่ยงเบนมาตรฐาน: {stats['std']:.6e} A")
            print(f"  ค่าต่ำสุด: {stats['min']:.6e} A")
            print(f"  ค่าสูงสุด: {stats['max']:.6e} A")
            print(f"  ค่ากลาง: {stats['median']:.6e} A")
            print(f"  จำนวนข้อมูล: {stats['count']} จุด")
            
            return stats
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการคำนวณ: {e}")
            return {}
    
    def smooth_data(self, window_size: int = 5) -> bool:
        """
        ทำให้ข้อมูลเรียบด้วย moving average
        
        Args:
            window_size: ขนาดของ window
            
        Returns:
            bool: True ถ้าสำเร็จ
        """
        if self.data is None or len(self.data) == 0:
            print("⚠️ ไม่มีข้อมูล")
            return False
        
        try:
            current_col = 'current' if 'current' in self.data.columns else self.data.columns[1]
            
            # คำนวณ moving average
            smoothed = self.data[current_col].rolling(window=window_size, center=True).mean()
            
            # สร้าง DataFrame ใหม่
            self.processed_data = self.data.copy()
            self.processed_data['current_smoothed'] = smoothed
            
            print(f"✅ ทำให้ข้อมูลเรียบด้วย window size = {window_size}")
            return True
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการทำให้เรียบ: {e}")
            return False
    
    def detect_peaks(self, threshold: Optional[float] = None) -> List[int]:
        """
        ตรวจจับจุดสูงสุด (peaks) ในข้อมูล
        
        Args:
            threshold: ค่าขั้นต่ำของ peak (ถ้าไม่ระบุจะใช้ mean + std)
            
        Returns:
            List[int]: index ของจุด peaks
        """
        if self.data is None or len(self.data) == 0:
            print("⚠️ ไม่มีข้อมูล")
            return []
        
        try:
            current_col = 'current' if 'current' in self.data.columns else self.data.columns[1]
            data_array = self.data[current_col].values
            
            # กำหนด threshold
            if threshold is None:
                threshold = np.mean(data_array) + np.std(data_array)
            
            # ตรวจจับ peaks
            peaks = []
            for i in range(1, len(data_array) - 1):
                if (data_array[i] > data_array[i-1] and 
                    data_array[i] > data_array[i+1] and 
                    data_array[i] > threshold):
                    peaks.append(i)
            
            print(f"✅ พบ peaks {len(peaks)} จุด")
            return peaks
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการตรวจจับ peaks: {e}")
            return []
    
    def calculate_concentration(self, 
                              current_value: float,
                              calibration_slope: float = 1.0,
                              calibration_intercept: float = 0.0) -> float:
        """
        คำนวณความเข้มข้นจากค่ากระแส (ใช้ calibration curve)
        
        Args:
            current_value: ค่ากระแสที่วัดได้ (A)
            calibration_slope: ค่าความชัน (slope) จาก calibration
            calibration_intercept: ค่าคงที่ (intercept) จาก calibration
            
        Returns:
            float: ความเข้มข้น
        """
        # สมการเส้นตรง: concentration = slope * current + intercept
        concentration = calibration_slope * current_value + calibration_intercept
        return concentration
    
    def plot_data(self, 
                 show_smoothed: bool = False,
                 show_peaks: bool = False,
                 save_filename: Optional[str] = None) -> bool:
        """
        พล็อตกราฟข้อมูล
        
        Args:
            show_smoothed: แสดงข้อมูลที่ smooth แล้วหรือไม่
            show_peaks: แสดง peaks หรือไม่
            save_filename: ชื่อไฟล์สำหรับบันทึกกราฟ
            
        Returns:
            bool: True ถ้าสำเร็จ
        """
        if self.data is None or len(self.data) == 0:
            print("⚠️ ไม่มีข้อมูล")
            return False
        
        try:
            time_col = 'time' if 'time' in self.data.columns else self.data.columns[0]
            current_col = 'current' if 'current' in self.data.columns else self.data.columns[1]
            
            plt.figure(figsize=(10, 6))
            
            # พล็อตข้อมูลต้นฉบับ
            plt.plot(self.data[time_col], self.data[current_col], 
                    'b-', label='ข้อมูลต้นฉบับ', alpha=0.7)
            
            # พล็อตข้อมูลที่ smooth แล้ว
            if show_smoothed and self.processed_data is not None:
                if 'current_smoothed' in self.processed_data.columns:
                    plt.plot(self.processed_data[time_col], 
                           self.processed_data['current_smoothed'],
                           'r-', label='ข้อมูลที่เรียบแล้ว', linewidth=2)
            
            # แสดง peaks
            if show_peaks:
                peaks = self.detect_peaks()
                if len(peaks) > 0:
                    plt.plot(self.data[time_col].iloc[peaks], 
                           self.data[current_col].iloc[peaks],
                           'go', label='Peaks', markersize=8)
            
            plt.xlabel('เวลา (วินาที)')
            plt.ylabel('กระแส (A)')
            plt.title('กราฟแสดงผลการวัดค่า')
            plt.legend()
            plt.grid(True, alpha=0.3)
            
            # บันทึกกราฟ
            if save_filename:
                os.makedirs(os.path.dirname(save_filename), exist_ok=True)
                plt.savefig(save_filename, dpi=300, bbox_inches='tight')
                print(f"✅ บันทึกกราฟที่: {save_filename}")
            
            plt.show()
            return True
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการพล็อตกราฟ: {e}")
            return False
    
    def export_to_excel(self, filename: Optional[str] = None) -> bool:
        """
        ส่งออกข้อมูลเป็นไฟล์ Excel
        
        Args:
            filename: ชื่อไฟล์
            
        Returns:
            bool: True ถ้าสำเร็จ
        """
        if self.data is None or len(self.data) == 0:
            print("⚠️ ไม่มีข้อมูล")
            return False
        
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"data/measurement_{timestamp}.xlsx"
            
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
            # สร้าง Excel writer
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Sheet 1: ข้อมูลต้นฉบับ
                self.data.to_excel(writer, sheet_name='Raw Data', index=False)
                
                # Sheet 2: สถิติ
                stats = self.calculate_statistics()
                if stats:
                    stats_df = pd.DataFrame([stats])
                    stats_df.to_excel(writer, sheet_name='Statistics', index=False)
                
                # Sheet 3: ข้อมูลที่ประมวลผลแล้ว (ถ้ามี)
                if self.processed_data is not None:
                    self.processed_data.to_excel(writer, sheet_name='Processed Data', index=False)
            
            print(f"✅ ส่งออกข้อมูลไปยัง: {filename}")
            return True
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการส่งออก: {e}")
            return False


# ฟังก์ชันทดสอบ
def test_processor():
    """ฟังก์ชันทดสอบการประมวลผลข้อมูล"""
    print("=" * 60)
    print("🧪 ทดสอบการประมวลผลข้อมูล")
    print("=" * 60)
    
    # สร้างข้อมูลทดสอบ
    print("\n📝 สร้างข้อมูลทดสอบ...")
    test_data = []
    for i in range(100):
        time = i * 0.1
        # สร้างข้อมูลจำลอง (sine wave + noise)
        current = 1e-6 * (np.sin(time) + 0.1 * np.random.randn())
        test_data.append({
            'time': time,
            'current': current,
            'timestamp': datetime.now()
        })
    
    # สร้าง processor
    processor = DataProcessor()
    
    # โหลดข้อมูล
    if processor.load_from_measurement(test_data):
        # คำนวณสถิติ
        stats = processor.calculate_statistics()
        
        # ทำให้ข้อมูลเรียบ
        processor.smooth_data(window_size=5)
        
        # ตรวจจับ peaks
        peaks = processor.detect_peaks()
        
        # คำนวณความเข้มข้นตัวอย่าง
        concentration = processor.calculate_concentration(
            current_value=stats['mean'],
            calibration_slope=1e6,  # ตัวอย่าง
            calibration_intercept=0.0
        )
        print(f"\n🧪 ความเข้มข้นที่คำนวณได้: {concentration:.2f} (หน่วยขึ้นกับ calibration)")
        
        # ส่งออกเป็น Excel
        processor.export_to_excel("data/test_output.xlsx")
        
        # พล็อตกราฟ (บันทึกเป็นไฟล์)
        print("\n📊 สร้างกราฟ...")
        processor.plot_data(
            show_smoothed=True,
            show_peaks=True,
            save_filename="data/test_plot.png"
        )
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    # รันฟังก์ชันทดสอบเมื่อรันไฟล์นี้โดยตรง
    test_processor()
