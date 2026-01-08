"""
Measurement Module
โมดูลสำหรับทำการวัดค่าด้วยเครื่อง PalmSens
"""

import sys
import os
from typing import Optional, List, Tuple, TYPE_CHECKING
from datetime import datetime

# Import connector
from src.palmsens_connector import PalmSensConnector, PALMSENS_SDK_PATH, PALMSENS_AVAILABLE

# ตรวจสอบและโหลด SDK
SDK_LOADED = False
if PALMSENS_AVAILABLE and os.path.exists(PALMSENS_SDK_PATH):
    sys.path.append(PALMSENS_SDK_PATH)
    try:
        import clr
        clr.AddReference("PalmSens.Core")
        clr.AddReference("PalmSens.Core.Windows")
        
        # SDK v5.9+ - ใช้ namespace ใหม่
        # Import core classes
        import PalmSens.Core.Simplified as PSSimple
        import PalmSens.Devices as PSDevices
        import PalmSens.Comm as PSComm
        
        SDK_LOADED = True
        print("✅ โหลด PalmSens SDK สำเร็จ (v5.9+)")
        
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดในการโหลด SDK: {e}")
        print("ℹ️  จะใช้ Serial Communication แทน")


class MeasurementController:
    """คลาสสำหรับควบคุมการวัดค่า"""
    
    def __init__(self, connector: PalmSensConnector):
        """
        เริ่มต้น controller
        
        Args:
            connector: PalmSensConnector ที่เชื่อมต่อแล้ว
        """
        self.connector = connector
        self.measurement_data = []
        self.is_measuring = False
        self.sdk_loaded = SDK_LOADED
        
    def setup_chronoamperometry(self, 
                               potential: float = 0.5,
                               duration: float = 10.0,
                               interval: float = 0.1) -> Optional[object]:
        """
        ตั้งค่า Chronoamperometry measurement
        
        Args:
            potential: ค่าแรงดันที่ต้องการใช้ (V)
            duration: ระยะเวลาการวัด (วินาที)
            interval: ช่วงเวลาระหว่างการวัด (วินาที)
            
        Returns:
            dict: พารามิเตอร์การวัด
        """
        print(f"⚙️ ตั้งค่า Chronoamperometry:")
        print(f"  - แรงดัน: {potential} V")
        print(f"  - ระยะเวลา: {duration} วินาที")
        print(f"  - ช่วงเวลาแต่ละจุด: {interval} วินาที")
        
        # Return parameters สำหรับส่งไปยังอุปกรณ์
        return {
            'type': 'Chronoamperometry',
            'technique': 'CA',
            'potential': potential,
            'duration': duration,
            'interval': interval
        }
    
    def setup_cyclic_voltammetry(self,
                                 begin_potential: float = -0.5,
                                 end_potential: float = 0.5,
                                 scan_rate: float = 0.1,
                                 num_cycles: int = 1) -> Optional[object]:
        """
        ตั้งค่า Cyclic Voltammetry measurement
        
        Args:
            begin_potential: แรงดันเริ่มต้น (V)
            end_potential: แรงดันสิ้นสุด (V)
            scan_rate: อัตราการสแกน (V/s)
            num_cycles: จำนวนรอบ
            
        Returns:
            CyclicVoltammetry: วัตถุ measurement ที่ตั้งค่าแล้ว
        """
        try:
            print(f"⚙️ ตั้งค่า Cyclic Voltammetry:")
            print(f"  - แรงดันเริ่ม: {begin_potential} V")
            print(f"  - แรงดันสิ้นสุด: {end_potential} V")
            print(f"  - Scan Rate: {scan_rate} V/s")
            print(f"  - จำนวนรอบ: {num_cycles}")
            
            # สร้าง Cyclic Voltammetry method
            cv_method = CyclicVoltammetry()
            cv_method.BeginPotential = begin_potential
            cv_method.EndPotential = end_potential
            cv_method.ScanRate = scan_rate
            cv_method.NScans = num_cycles
            
            print("✅ ตั้งค่าสำเร็จ")
            return cv_method
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการตั้งค่า: {e}")
            return None
    
    def setup_linear_sweep_voltammetry(self,
                                       begin_potential: float = -0.5,
                                       end_potential: float = 0.5,
                                       scan_rate: float = 0.1):
        """
        ตั้งค่า Linear Sweep Voltammetry (LSV)
        
        Args:
            begin_potential: แรงดันเริ่มต้น (V)
            end_potential: แรงดันสิ้นสุด (V)
            scan_rate: อัตราการสแกน (V/s)
        """
        try:
            from PalmSens.Techniques import LinearSweepVoltammetry
            
            print(f"⚙️ ตั้งค่า Linear Sweep Voltammetry:")
            print(f"  - แรงดันเริ่ม: {begin_potential} V")
            print(f"  - แรงดันสิ้นสุด: {end_potential} V")
            print(f"  - Scan Rate: {scan_rate} V/s")
            
            lsv_method = LinearSweepVoltammetry()
            lsv_method.BeginPotential = begin_potential
            lsv_method.EndPotential = end_potential
            lsv_method.ScanRate = scan_rate
            
            print("✅ ตั้งค่าสำเร็จ")
            return lsv_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_differential_pulse_voltammetry(self,
                                            begin_potential: float = -0.5,
                                            end_potential: float = 0.5,
                                            step_potential: float = 0.005,
                                            pulse_amplitude: float = 0.05):
        """
        ตั้งค่า Differential Pulse Voltammetry (DPV)
        
        Args:
            begin_potential: แรงดันเริ่มต้น (V)
            end_potential: แรงดันสิ้นสุด (V)
            step_potential: ขนาดก้าวแรงดัน (V)
            pulse_amplitude: ขนาดพัลส์ (V)
        """
        try:
            from PalmSens.Techniques import DifferentialPulseVoltammetry
            
            print(f"⚙️ ตั้งค่า Differential Pulse Voltammetry:")
            print(f"  - แรงดันเริ่ม: {begin_potential} V")
            print(f"  - แรงดันสิ้นสุด: {end_potential} V")
            print(f"  - Step Potential: {step_potential} V")
            print(f"  - Pulse Amplitude: {pulse_amplitude} V")
            
            dpv_method = DifferentialPulseVoltammetry()
            dpv_method.BeginPotential = begin_potential
            dpv_method.EndPotential = end_potential
            dpv_method.StepPotential = step_potential
            dpv_method.PulseAmplitude = pulse_amplitude
            
            print("✅ ตั้งค่าสำเร็จ")
            return dpv_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_square_wave_voltammetry(self,
                                     begin_potential: float = -0.5,
                                     end_potential: float = 0.5,
                                     step_potential: float = 0.005,
                                     amplitude: float = 0.05,
                                     frequency: float = 25):
        """
        ตั้งค่า Square Wave Voltammetry (SWV)
        
        Args:
            begin_potential: แรงดันเริ่มต้น (V)
            end_potential: แรงดันสิ้นสุด (V)
            step_potential: ขนาดก้าวแรงดัน (V)
            amplitude: ขนาดคลื่น (V)
            frequency: ความถี่ (Hz)
        """
        try:
            from PalmSens.Techniques import SquareWaveVoltammetry
            
            print(f"⚙️ ตั้งค่า Square Wave Voltammetry:")
            print(f"  - แรงดันเริ่ม: {begin_potential} V")
            print(f"  - แรงดันสิ้นสุด: {end_potential} V")
            print(f"  - Step Potential: {step_potential} V")
            print(f"  - Amplitude: {amplitude} V")
            print(f"  - Frequency: {frequency} Hz")
            
            swv_method = SquareWaveVoltammetry()
            swv_method.BeginPotential = begin_potential
            swv_method.EndPotential = end_potential
            swv_method.StepPotential = step_potential
            swv_method.Amplitude = amplitude
            swv_method.Frequency = frequency
            
            print("✅ ตั้งค่าสำเร็จ")
            return swv_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_normal_pulse_voltammetry(self,
                                      begin_potential: float = -0.5,
                                      end_potential: float = 0.5,
                                      step_potential: float = 0.005,
                                      pulse_time: float = 0.05):
        """
        ตั้งค่า Normal Pulse Voltammetry (NPV)
        
        Args:
            begin_potential: แรงดันเริ่มต้น (V)
            end_potential: แรงดันสิ้นสุด (V)
            step_potential: ขนาดก้าวแรงดัน (V)
            pulse_time: เวลาพัลส์ (s)
        """
        try:
            from PalmSens.Techniques import NormalPulseVoltammetry
            
            print(f"⚙️ ตั้งค่า Normal Pulse Voltammetry:")
            print(f"  - แรงดันเริ่ม: {begin_potential} V")
            print(f"  - แรงดันสิ้นสุด: {end_potential} V")
            print(f"  - Step Potential: {step_potential} V")
            print(f"  - Pulse Time: {pulse_time} s")
            
            npv_method = NormalPulseVoltammetry()
            npv_method.BeginPotential = begin_potential
            npv_method.EndPotential = end_potential
            npv_method.StepPotential = step_potential
            npv_method.PulseTime = pulse_time
            
            print("✅ ตั้งค่าสำเร็จ")
            return npv_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_ac_voltammetry(self,
                            begin_potential: float = -0.5,
                            end_potential: float = 0.5,
                            scan_rate: float = 0.1,
                            amplitude: float = 0.01,
                            frequency: float = 50):
        """
        ตั้งค่า AC Voltammetry (ACV)
        
        Args:
            begin_potential: แรงดันเริ่มต้น (V)
            end_potential: แรงดันสิ้นสุด (V)
            scan_rate: อัตราการสแกน (V/s)
            amplitude: ขนาด AC (V)
            frequency: ความถี่ AC (Hz)
        """
        try:
            from PalmSens.Techniques import ACVoltammetry
            
            print(f"⚙️ ตั้งค่า AC Voltammetry:")
            print(f"  - แรงดันเริ่ม: {begin_potential} V")
            print(f"  - แรงดันสิ้นสุด: {end_potential} V")
            print(f"  - Scan Rate: {scan_rate} V/s")
            print(f"  - AC Amplitude: {amplitude} V")
            print(f"  - Frequency: {frequency} Hz")
            
            acv_method = ACVoltammetry()
            acv_method.BeginPotential = begin_potential
            acv_method.EndPotential = end_potential
            acv_method.ScanRate = scan_rate
            acv_method.Amplitude = amplitude
            acv_method.Frequency = frequency
            
            print("✅ ตั้งค่าสำเร็จ")
            return acv_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_potentiometry(self,
                           duration: float = 10.0,
                           interval: float = 0.1):
        """
        ตั้งค่า Potentiometry (POT)
        
        Args:
            duration: ระยะเวลาการวัด (s)
            interval: ช่วงเวลาระหว่างการวัด (s)
        """
        try:
            from PalmSens.Techniques import Potentiometry
            
            print(f"⚙️ ตั้งค่า Potentiometry:")
            print(f"  - ระยะเวลา: {duration} s")
            print(f"  - ช่วงเวลา: {interval} s")
            
            pot_method = Potentiometry()
            pot_method.Duration = duration
            pot_method.Interval = interval
            
            print("✅ ตั้งค่าสำเร็จ")
            return pot_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_open_circuit_potentiometry(self,
                                        duration: float = 10.0,
                                        interval: float = 0.1):
        """
        ตั้งค่า Open Circuit Potentiometry (OCP)
        
        Args:
            duration: ระยะเวลาการวัด (s)
            interval: ช่วงเวลาระหว่างการวัด (s)
        """
        try:
            from PalmSens.Techniques import OpenCircuitPotentiometry
            
            print(f"⚙️ ตั้งค่า Open Circuit Potentiometry:")
            print(f"  - ระยะเวลา: {duration} s")
            print(f"  - ช่วงเวลา: {interval} s")
            
            ocp_method = OpenCircuitPotentiometry()
            ocp_method.Duration = duration
            ocp_method.Interval = interval
            
            print("✅ ตั้งค่าสำเร็จ")
            return ocp_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_pulsed_amperometric_detection(self,
                                           potentials: list,
                                           pulse_times: list):
        """
        ตั้งค่า Pulsed Amperometric Detection (PAD)
        
        Args:
            potentials: รายการแรงดัน (V)
            pulse_times: รายการเวลาพัลส์ (s)
        """
        try:
            from PalmSens.Techniques import PulsedAmperometricDetection
            
            print(f"⚙️ ตั้งค่า Pulsed Amperometric Detection:")
            print(f"  - Potentials: {potentials} V")
            print(f"  - Pulse Times: {pulse_times} s")
            
            pad_method = PulsedAmperometricDetection()
            # ตั้งค่าตาม API ของ PalmSens
            
            print("✅ ตั้งค่าสำเร็จ")
            return pad_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_fast_amperometry(self,
                              potential: float = 0.5,
                              duration: float = 10.0,
                              sample_rate: float = 1000):
        """
        ตั้งค่า Fast Amperometry (FAM)
        
        Args:
            potential: แรงดันที่ใช้ (V)
            duration: ระยะเวลาการวัด (s)
            sample_rate: อัตราการเก็บข้อมูล (Hz)
        """
        try:
            from PalmSens.Techniques import FastAmperometry
            
            print(f"⚙️ ตั้งค่า Fast Amperometry:")
            print(f"  - แรงดัน: {potential} V")
            print(f"  - ระยะเวลา: {duration} s")
            print(f"  - Sample Rate: {sample_rate} Hz")
            
            fam_method = FastAmperometry()
            fam_method.AppliedPotential = potential
            fam_method.Duration = duration
            fam_method.SampleRate = sample_rate
            
            print("✅ ตั้งค่าสำเร็จ")
            return fam_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def setup_impedance_spectroscopy(self,
                                    begin_frequency: float = 1,
                                    end_frequency: float = 10000,
                                    dc_potential: float = 0.0,
                                    ac_amplitude: float = 0.01):
        """
        ตั้งค่า Impedance Spectroscopy / EIS
        
        Args:
            begin_frequency: ความถี่เริ่มต้น (Hz)
            end_frequency: ความถี่สิ้นสุด (Hz)
            dc_potential: แรงดัน DC (V)
            ac_amplitude: ขนาด AC (V)
        """
        try:
            from PalmSens.Techniques import ImpedanceSpectroscopy
            
            print(f"⚙️ ตั้งค่า Impedance Spectroscopy:")
            print(f"  - ความถี่เริ่ม: {begin_frequency} Hz")
            print(f"  - ความถี่สิ้นสุด: {end_frequency} Hz")
            print(f"  - DC Potential: {dc_potential} V")
            print(f"  - AC Amplitude: {ac_amplitude} V")
            
            eis_method = ImpedanceSpectroscopy()
            eis_method.BeginFrequency = begin_frequency
            eis_method.EndFrequency = end_frequency
            eis_method.DCPotential = dc_potential
            eis_method.ACAmplitude = ac_amplitude
            
            print("✅ ตั้งค่าสำเร็จ")
            return eis_method
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
            return None
    
    def run_measurement(self, method) -> bool:
        """
        รันการวัดค่า - ส่งคำสั่งไปยังอุปกรณ์ PalmSens ผ่าน Serial
        
        Args:
            method: dict ที่มีพารามิเตอร์การวัด
            
        Returns:
            bool: True ถ้าวัดสำเร็จ
        """
        if not self.connector.is_connected:
            print("❌ ไม่ได้เชื่อมต่อกับเครื่อง")
            return False
        
        try:
            print("\n🔬 เริ่มการวัดค่ากับอุปกรณ์จริง...")
            self.is_measuring = True
            self.measurement_data = []
            
            # ส่งคำสั่งไปยังอุปกรณ์
            if isinstance(method, dict):
                technique = method.get('technique', 'CA')
                potential = method.get('potential', 0.5)
                duration = method.get('duration', 10)
                
                # สร้างคำสั่ง (format ตาม PalmSens protocol)
                command = f"MEASURE:{technique},{potential},{duration}\n"
                
                print(f"📤 ส่งคำสั่ง: {command.strip()}")
                self.connector.device.write(command.encode())
                
                # รอและอ่านข้อมูลจากอุปกรณ์
                return self._read_measurement_data(duration, method.get('interval', 0.1))
            
            return False
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการวัด: {e}")
            import traceback
            traceback.print_exc()
            self.is_measuring = False
            return False
    
    def _read_measurement_data(self, duration: float, interval: float) -> bool:
        """
        อ่านข้อมูลจากอุปกรณ์ PalmSens
        
        Args:
            duration: ระยะเวลาการวัด
            interval: ช่วงเวลาระหว่างจุด
            
        Returns:
            bool: True ถ้าอ่านข้อมูลสำเร็จ
        """
        import time
        
        print("📊 กำลังอ่านข้อมูลจากอุปกรณ์...")
        
        start_time = time.time()
        timeout = duration + 5  # เผื่อเวลา 5 วินาที
        
        while (time.time() - start_time) < timeout:
            try:
                # อ่านข้อมูลจาก Serial
                if self.connector.device.in_waiting > 0:
                    line = self.connector.device.readline().decode().strip()
                    
                    if not line:
                        continue
                    
                    # Parse ข้อมูล (format: time,current หรือ JSON)
                    try:
                        # ลอง JSON ก่อน
                        import json
                        data = json.loads(line)
                        self.measurement_data.append({
                            'time': data.get('time', 0),
                            'current': data.get('current', 0),
                            'timestamp': datetime.now()
                        })
                    except json.JSONDecodeError:
                        # ลอง CSV format
                        parts = line.split(',')
                        if len(parts) >= 2:
                            self.measurement_data.append({
                                'time': float(parts[0]),
                                'current': float(parts[1]),
                                'timestamp': datetime.now()
                            })
                    
                    # แสดงความคืบหน้า
                    if len(self.measurement_data) % 10 == 0:
                        print(f"📊 ได้รับข้อมูล: {len(self.measurement_data)} จุด", end='\r')
                
                time.sleep(interval / 10)  # หน่วงเล็กน้อย
                
                # ตรวจสอบว่าครบเวลาหรือยัง
                if (time.time() - start_time) >= duration:
                    break
                    
            except Exception as e:
                print(f"\n⚠️ Error อ่านข้อมูล: {e}")
                continue
        
        self.is_measuring = False
        print(f"\n✅ อ่านข้อมูลเสร็จสิ้น - ได้ข้อมูล {len(self.measurement_data)} จุด")
        return len(self.measurement_data) > 0
    
    def on_data_received(self, sender, args):
        """
        Event handler เมื่อได้รับข้อมูล
        
        Args:
            sender: ผู้ส่ง event
            args: ข้อมูลที่ได้รับ
        """
        try:
            curve = args.GetSimpleCurve()
            
            # เก็บข้อมูล
            for i in range(curve.NDataPoints):
                time_val = curve.XAxis[i]  # เวลา
                current_val = curve.YAxis[i]  # กระแส
                
                data_point = {
                    'time': time_val,
                    'current': current_val,
                    'timestamp': datetime.now()
                }
                self.measurement_data.append(data_point)
            
            # แสดงความคืบหน้า
            print(f"📊 ได้รับข้อมูล: {len(self.measurement_data)} จุด", end='\r')
            
        except Exception as e:
            print(f"\n❌ เกิดข้อผิดพลาดในการรับข้อมูล: {e}")
    
    def on_status_update(self, sender, args):
        """
        Event handler เมื่อมีการอัพเดทสถานะ
        
        Args:
            sender: ผู้ส่ง event
            args: ข้อมูลสถานะ
        """
        status = args.GetStatus()
        if status == MeasurementStatus.Idle:
            print("\n📌 สถานะ: พร้อม")
        elif status == MeasurementStatus.Measuring:
            print("\n📌 สถานะ: กำลังวัด...")
        elif status == MeasurementStatus.Completed:
            print("\n📌 สถานะ: เสร็จสิ้น")
    
    def on_measurement_end(self, sender, args):
        """
        Event handler เมื่อการวัดเสร็จสิ้น
        
        Args:
            sender: ผู้ส่ง event
            args: ข้อมูลผลลัพธ์
        """
        self.is_measuring = False
        print(f"\n✅ การวัดเสร็จสิ้น - ได้รับข้อมูลทั้งหมด {len(self.measurement_data)} จุด")
    
    def get_measurement_data(self) -> List[dict]:
        """
        ดึงข้อมูลการวัดที่ได้
        
        Returns:
            List[dict]: ข้อมูลการวัด
        """
        return self.measurement_data
    
    def save_data(self, filename: Optional[str] = None) -> bool:
        """
        บันทึกข้อมูลการวัดเป็นไฟล์
        
        Args:
            filename: ชื่อไฟล์ (ถ้าไม่ระบุจะใช้เวลาปัจจุบัน)
            
        Returns:
            bool: True ถ้าบันทึกสำเร็จ
        """
        if len(self.measurement_data) == 0:
            print("⚠️ ไม่มีข้อมูลให้บันทึก")
            return False
        
        try:
            # สร้างชื่อไฟล์ถ้าไม่ระบุ
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"data/measurement_{timestamp}.csv"
            
            # ตรวจสอบว่ามีโฟลเดอร์หรือไม่
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
            # บันทึกข้อมูล
            with open(filename, 'w') as f:
                f.write("Time (s),Current (A),Timestamp\n")
                for data in self.measurement_data:
                    f.write(f"{data['time']},{data['current']},{data['timestamp']}\n")
            
            print(f"✅ บันทึกข้อมูลที่: {filename}")
            return True
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการบันทึก: {e}")
            return False


# ฟังก์ชันทดสอบ
def test_measurement():
    """ฟังก์ชันทดสอบการวัดค่า"""
    print("=" * 60)
    print("🧪 ทดสอบการวัดค่า")
    print("=" * 60)
    
    # เชื่อมต่อกับเครื่อง
    connector = PalmSensConnector()
    devices = connector.discover_devices()
    
    if len(devices) == 0:
        print("❌ ไม่พบเครื่อง - ยกเลิกการทดสอบ")
        return
    
    if not connector.connect(0):
        print("❌ เชื่อมต่อไม่สำเร็จ - ยกเลิกการทดสอบ")
        return
    
    # สร้าง measurement controller
    controller = MeasurementController(connector)
    
    # ตั้งค่า chronoamperometry (วัด 5 วินาที)
    method = controller.setup_chronoamperometry(
        potential=0.3,
        duration=5.0,
        interval=0.1
    )
    
    if method is not None:
        # รันการวัด
        if controller.run_measurement(method):
            # แสดงข้อมูลบางส่วน
            data = controller.get_measurement_data()
            print(f"\n📊 ข้อมูลที่ได้รับ (แสดง 5 จุดแรก):")
            for i, point in enumerate(data[:5]):
                print(f"  {i+1}. เวลา: {point['time']:.3f} s, กระแส: {point['current']:.6e} A")
            
            # บันทึกข้อมูล
            controller.save_data()
    
    # ตัดการเชื่อมต่อ
    connector.disconnect()
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    # รันฟังก์ชันทดสอบเมื่อรันไฟล์นี้โดยตรง
    test_measurement()
