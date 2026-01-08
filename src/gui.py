"""
GUI Module
โมดูล GUI สำหรับแอพวัดค่าในเลือดด้วย tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
from datetime import datetime
from typing import Optional
import sys
import os

# เพิ่ม path สำหรับ import modules
sys.path.insert(0, os.path.dirname(__file__))

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# ตั้งค่า font สำหรับภาษาไทย
try:
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['Tahoma', 'Arial', 'DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False
except:
    pass

# Import modules
PalmSensConnector = None
MeasurementController = None
DataProcessor = None
USE_MOCK = False

# ตรวจสอบว่าต้องการบังคับใช้ Mock mode หรือไม่
FORCE_MOCK = os.getenv('FORCE_MOCK_MODE', 'false').lower() == 'true'

try:
    # พยายามโหลด data_processor ก่อน (ไม่ขึ้นกับ PalmSens)
    from data_processor import DataProcessor
    
    if FORCE_MOCK:
        raise ImportError("Forced Mock Mode")
    
    # ลอง import PalmSens modules
    from palmsens_connector import PalmSensConnector, PALMSENS_AVAILABLE
    from measurement import MeasurementController
    
    # ถ้า PalmSens ไม่พร้อม จะใช้ Mock แทน
    if not PALMSENS_AVAILABLE:
        raise ImportError("PalmSens SDK not available")
    
    USE_MOCK = False
    print("✅ โหลด PalmSens modules สำเร็จ - พร้อมใช้เครื่องจริง")
    print("   (ถ้าต้องการใช้ Mock ให้ตั้ง FORCE_MOCK_MODE=true)")
    
except ImportError as e:
    print(f"⚠️ ไม่พบ PalmSens modules ({e}) - ใช้ Mock mode")
    # ใช้ Mock แทน
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tests'))
    try:
        from mock_palmsens import MockPalmSensConnector as PalmSensConnector
        from mock_palmsens import MockMeasurementController as MeasurementController
        # ลอง import DataProcessor อีกครั้งถ้ายังไม่ได้
        if DataProcessor is None:
            sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
            from data_processor import DataProcessor
        USE_MOCK = True
        print("✅ ใช้ Mock mode - สามารถทดสอบได้โดยไม่ต้องมีเครื่อง PalmSens")
    except ImportError as e:
        print(f"❌ ไม่สามารถ import modules ได้: {e}")
        print("กรุณาตรวจสอบ:")
        print("  1. ติดตั้ง dependencies: pip install -r requirements.txt")
        print("  2. อยู่ใน virtual environment")
        print("  3. ไฟล์ทั้งหมดอยู่ในโฟลเดอร์ที่ถูกต้อง")


class BloodMeasurementApp:
    """แอพพลิเคชันหลักสำหรับวัดค่าในเลือด"""
    
    def __init__(self, root):
        """
        เริ่มต้นแอพ
        
        Args:
            root: Tk root window
        """
        self.root = root
        
        # ตรวจสอบว่า import สำเร็จหรือไม่
        if PalmSensConnector is None:
            messagebox.showerror(
                "ข้อผิดพลาด",
                "ไม่สามารถโหลด modules ได้\n\n"
                "กรุณาตรวจสอบ:\n"
                "1. ไฟล์ทั้งหมดอยู่ในโฟลเดอร์ที่ถูกต้อง\n"
                "2. ติดตั้ง dependencies ครบถ้วน (pip install -r requirements.txt)\n"
                "3. อยู่ใน virtual environment (venv)"
            )
            root.destroy()
            return
        
        title = "แอพวัดค่าในเลือด - PalmSens"
        if USE_MOCK:
            title += " [MOCK MODE - ทดสอบ]"
        
        self.root.title(title)
        self.root.geometry("1200x800")
        
        # ตัวแปรสำคัญ
        self.connector: Optional[PalmSensConnector] = None
        self.controller: Optional[MeasurementController] = None
        self.processor: Optional[DataProcessor] = None
        self.is_connected = False
        self.is_measuring = False
        
        # สร้าง UI
        self.create_widgets()
        
        # เริ่มต้น connector
        try:
            self.connector = PalmSensConnector()
            if USE_MOCK:
                self.update_status("ใช้ Mock mode - ข้อมูลจำลอง")
        except Exception as e:
            messagebox.showerror("ข้อผิดพลาด", f"ไม่สามารถสร้าง connector ได้: {e}")
        
    def create_widgets(self):
        """สร้าง widgets ทั้งหมด"""
        
        # === หัวข้อ ===
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🔬 แอพวัดค่าในเลือด - PalmSens",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=10)
        
        # === พื้นที่หลัก ===
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # แบ่งเป็น 2 คอลัมน์
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 5))
        
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # === คอลัมน์ซ้าย: ควบคุม ===
        self.create_connection_panel(left_frame)
        self.create_measurement_panel(left_frame)
        self.create_data_panel(left_frame)
        
        # === คอลัมน์ขวา: กราฟ ===
        self.create_plot_panel(right_frame)
        
        # === Status bar ===
        self.create_status_bar()
        
    def create_connection_panel(self, parent):
        """สร้างแผงควบคุมการเชื่อมต่อ"""
        panel = tk.LabelFrame(parent, text="🔌 การเชื่อมต่อ", font=("Arial", 12, "bold"))
        panel.pack(fill=tk.X, pady=(0, 10))
        
        # ปุ่มค้นหาเครื่อง
        tk.Button(
            panel,
            text="🔍 ค้นหาเครื่อง",
            command=self.discover_devices,
            bg="#3498db",
            fg="white",
            font=("Arial", 10),
            cursor="hand2"
        ).pack(fill=tk.X, padx=10, pady=5)
        
        # รายการเครื่อง
        tk.Label(panel, text="เลือกเครื่อง:").pack(anchor=tk.W, padx=10)
        self.device_combo = ttk.Combobox(panel, state="readonly")
        self.device_combo.pack(fill=tk.X, padx=10, pady=5)
        
        # ปุ่มเชื่อมต่อ/ตัดการเชื่อมต่อ
        self.connect_btn = tk.Button(
            panel,
            text="เชื่อมต่อ",
            command=self.toggle_connection,
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        )
        self.connect_btn.pack(fill=tk.X, padx=10, pady=5)
        
        # สถานะการเชื่อมต่อ
        self.connection_status = tk.Label(
            panel,
            text="● ไม่ได้เชื่อมต่อ",
            fg="red",
            font=("Arial", 10)
        )
        self.connection_status.pack(pady=5)
        
    def create_measurement_panel(self, parent):
        """สร้างแผงควบคุมการวัด"""
        panel = tk.LabelFrame(parent, text="📊 การวัดค่า", font=("Arial", 12, "bold"))
        panel.pack(fill=tk.X, pady=(0, 10))
        
        # ประเภทการวัด
        tk.Label(panel, text="ประเภทการวัด:").pack(anchor=tk.W, padx=10, pady=(5, 0))
        
        measurement_types = [
            "Chronoamperometry (CA)",
            "Cyclic Voltammetry (CV)",
            "Linear Sweep Voltammetry (LSV)",
            "Differential Pulse Voltammetry (DPV)",
            "Square Wave Voltammetry (SWV)",
            "Normal Pulse Voltammetry (NPV)",
            "AC Voltammetry (ACV)",
            "Potentiometry (POT)",
            "Open Circuit Potentiometry (OCP)",
            "Fast Amperometry (FAM)",
            "Impedance Spectroscopy (EIS)"
        ]
        
        self.measurement_type = ttk.Combobox(
            panel,
            values=measurement_types,
            state="readonly",
            width=35
        )
        self.measurement_type.set("Chronoamperometry (CA)")
        self.measurement_type.pack(fill=tk.X, padx=10, pady=5)
        self.measurement_type.bind("<<ComboboxSelected>>", self.on_measurement_type_changed)
        
        # ค่าพารามิเตอร์
        params_frame = tk.Frame(panel)
        params_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # แรงดัน
        tk.Label(params_frame, text="แรงดัน (V):").grid(row=0, column=0, sticky=tk.W)
        self.potential_entry = tk.Entry(params_frame, width=15)
        self.potential_entry.insert(0, "0.5")
        self.potential_entry.grid(row=0, column=1, padx=5)
        
        # ระยะเวลา
        tk.Label(params_frame, text="ระยะเวลา (s):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.duration_entry = tk.Entry(params_frame, width=15)
        self.duration_entry.insert(0, "10.0")
        self.duration_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # ช่วงเวลา
        tk.Label(params_frame, text="ช่วงเวลา (s):").grid(row=2, column=0, sticky=tk.W)
        self.interval_entry = tk.Entry(params_frame, width=15)
        self.interval_entry.insert(0, "0.1")
        self.interval_entry.grid(row=2, column=1, padx=5)
        
        # ปุ่มเริ่มวัด
        self.measure_btn = tk.Button(
            panel,
            text="▶ เริ่มวัด",
            command=self.start_measurement,
            bg="#e67e22",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            state=tk.DISABLED
        )
        self.measure_btn.pack(fill=tk.X, padx=10, pady=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(panel, mode='indeterminate')
        self.progress.pack(fill=tk.X, padx=10, pady=5)
        
    def create_data_panel(self, parent):
        """สร้างแผงจัดการข้อมูล"""
        panel = tk.LabelFrame(parent, text="💾 จัดการข้อมูล", font=("Arial", 12, "bold"))
        panel.pack(fill=tk.X, pady=(0, 10))
        
        # ปุ่มบันทึก
        tk.Button(
            panel,
            text="💾 บันทึกข้อมูล CSV",
            command=self.save_data_csv,
            bg="#9b59b6",
            fg="white",
            font=("Arial", 10),
            cursor="hand2"
        ).pack(fill=tk.X, padx=10, pady=5)
        
        # ปุ่มส่งออก Excel
        tk.Button(
            panel,
            text="📊 ส่งออก Excel",
            command=self.export_excel,
            bg="#9b59b6",
            fg="white",
            font=("Arial", 10),
            cursor="hand2"
        ).pack(fill=tk.X, padx=10, pady=5)
        
        # ปุ่มโหลดข้อมูล
        tk.Button(
            panel,
            text="📂 โหลดข้อมูล",
            command=self.load_data,
            bg="#34495e",
            fg="white",
            font=("Arial", 10),
            cursor="hand2"
        ).pack(fill=tk.X, padx=10, pady=5)
        
        # สถิติ
        stats_frame = tk.LabelFrame(panel, text="📈 สถิติ")
        stats_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.stats_text = tk.Text(stats_frame, height=6, font=("Courier", 9))
        self.stats_text.pack(fill=tk.X, padx=5, pady=5)
        self.stats_text.insert("1.0", "ยังไม่มีข้อมูล")
        self.stats_text.config(state=tk.DISABLED)
        
    def create_plot_panel(self, parent):
        """สร้างแผงแสดงกราฟ"""
        panel = tk.LabelFrame(parent, text="📈 กราฟแสดงผล", font=("Arial", 12, "bold"))
        panel.pack(fill=tk.BOTH, expand=True)
        
        # สร้าง matplotlib figure
        self.fig = Figure(figsize=(8, 6), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Current (A)")
        self.ax.set_title("Measurement Graph")
        self.ax.grid(True, alpha=0.3)
        
        # สร้าง canvas
        self.canvas = FigureCanvasTkAgg(self.fig, panel)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Toolbar
        toolbar_frame = tk.Frame(panel)
        toolbar_frame.pack(fill=tk.X, padx=5)
        
        tk.Button(
            toolbar_frame,
            text="🔄 รีเฟรชกราฟ",
            command=self.refresh_plot,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=2)
        
        tk.Button(
            toolbar_frame,
            text="💾 บันทึกกราฟ",
            command=self.save_plot,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=2)
        
    def create_status_bar(self):
        """สร้าง status bar"""
        self.status_bar = tk.Label(
            self.root,
            text="พร้อมใช้งาน",
            bd=1,
            relief=tk.SUNKEN,
            anchor=tk.W,
            font=("Arial", 9)
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    # === ฟังก์ชันควบคุม ===
    
    def discover_devices(self):
        """ค้นหาเครื่อง PalmSens"""
        self.update_status("กำลังค้นหาเครื่อง...")
        
        devices = self.connector.discover_devices()
        
        if devices:
            self.device_combo['values'] = devices
            self.device_combo.current(0)
            self.update_status(f"พบเครื่อง {len(devices)} เครื่อง")
            messagebox.showinfo("สำเร็จ", f"พบเครื่อง {len(devices)} เครื่อง")
        else:
            self.update_status("ไม่พบเครื่อง")
            messagebox.showwarning("ไม่พบเครื่อง", "กรุณาตรวจสอบการเชื่อมต่อและ driver")
            
    def toggle_connection(self):
        """สลับการเชื่อมต่อ/ตัดการเชื่อมต่อ"""
        if not self.is_connected:
            # เชื่อมต่อ
            if self.device_combo.get() == "":
                messagebox.showwarning("แจ้งเตือน", "กรุณาค้นหาและเลือกเครื่องก่อน")
                return
            
            self.update_status("กำลังเชื่อมต่อ...")
            device_index = self.device_combo.current()
            
            if self.connector.connect(device_index):
                self.is_connected = True
                self.connect_btn.config(text="ตัดการเชื่อมต่อ", bg="#e74c3c")
                self.connection_status.config(text="● เชื่อมต่อแล้ว", fg="green")
                self.measure_btn.config(state=tk.NORMAL)
                self.update_status("เชื่อมต่อสำเร็จ")
                
                # สร้าง controller
                self.controller = MeasurementController(self.connector)
                
                messagebox.showinfo("สำเร็จ", "เชื่อมต่อกับเครื่องสำเร็จ")
            else:
                self.update_status("เชื่อมต่อล้มเหลว")
                messagebox.showerror("ข้อผิดพลาด", "ไม่สามารถเชื่อมต่อกับเครื่องได้")
        else:
            # ตัดการเชื่อมต่อ
            self.connector.disconnect()
            self.is_connected = False
            self.connect_btn.config(text="เชื่อมต่อ", bg="#27ae60")
            self.connection_status.config(text="● ไม่ได้เชื่อมต่อ", fg="red")
            self.measure_btn.config(state=tk.DISABLED)
            self.update_status("ตัดการเชื่อมต่อแล้ว")
            
    def start_measurement(self):
        """เริ่มการวัดค่า"""
        if not self.is_connected:
            messagebox.showwarning("แจ้งเตือน", "กรุณาเชื่อมต่อกับเครื่องก่อน")
            return
        
        if self.is_measuring:
            messagebox.showwarning("แจ้งเตือน", "กำลังวัดอยู่")
            return
        
        # รับค่าพารามิเตอร์
        try:
            potential = float(self.potential_entry.get())
            duration = float(self.duration_entry.get())
            interval = float(self.interval_entry.get())
        except ValueError:
            messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกค่าพารามิเตอร์ที่ถูกต้อง")
            return
        
        # รันการวัดในเธรดแยก
        self.is_measuring = True
        self.measure_btn.config(state=tk.DISABLED)
        self.progress.start()
        self.update_status("กำลังวัดค่า...")
        
        def measurement_thread():
            # ตั้งค่า method ตามประเภทที่เลือก
            technique = self.measurement_type.get()
            method = None
            
            if "Chronoamperometry" in technique:
                method = self.controller.setup_chronoamperometry(
                    potential=potential,
                    duration=duration,
                    interval=interval
                )
            elif "Cyclic Voltammetry" in technique:
                method = self.controller.setup_cyclic_voltammetry(
                    begin_potential=-potential,
                    end_potential=potential,
                    scan_rate=0.1,
                    num_cycles=1
                )
            elif "Linear Sweep" in technique:
                if hasattr(self.controller, 'setup_linear_sweep_voltammetry'):
                    method = self.controller.setup_linear_sweep_voltammetry(
                        begin_potential=-potential,
                        end_potential=potential,
                        scan_rate=0.1
                    )
            elif "Differential Pulse" in technique:
                if hasattr(self.controller, 'setup_differential_pulse_voltammetry'):
                    method = self.controller.setup_differential_pulse_voltammetry(
                        begin_potential=-potential,
                        end_potential=potential,
                        step_potential=0.005,
                        pulse_amplitude=0.05
                    )
            elif "Square Wave" in technique:
                if hasattr(self.controller, 'setup_square_wave_voltammetry'):
                    method = self.controller.setup_square_wave_voltammetry(
                        begin_potential=-potential,
                        end_potential=potential,
                        step_potential=0.005,
                        amplitude=0.05,
                        frequency=25
                    )
            elif "Normal Pulse" in technique:
                if hasattr(self.controller, 'setup_normal_pulse_voltammetry'):
                    method = self.controller.setup_normal_pulse_voltammetry(
                        begin_potential=-potential,
                        end_potential=potential,
                        step_potential=0.005,
                        pulse_time=0.05
                    )
            elif "AC Voltammetry" in technique:
                if hasattr(self.controller, 'setup_ac_voltammetry'):
                    method = self.controller.setup_ac_voltammetry(
                        begin_potential=-potential,
                        end_potential=potential,
                        scan_rate=0.1,
                        amplitude=0.01,
                        frequency=50
                    )
            elif "Potentiometry" in technique and "Open" not in technique:
                if hasattr(self.controller, 'setup_potentiometry'):
                    method = self.controller.setup_potentiometry(
                        duration=duration,
                        interval=interval
                    )
            elif "Open Circuit" in technique:
                if hasattr(self.controller, 'setup_open_circuit_potentiometry'):
                    method = self.controller.setup_open_circuit_potentiometry(
                        duration=duration,
                        interval=interval
                    )
            elif "Fast Amperometry" in technique:
                if hasattr(self.controller, 'setup_fast_amperometry'):
                    method = self.controller.setup_fast_amperometry(
                        potential=potential,
                        duration=duration,
                        sample_rate=1000
                    )
            elif "Impedance" in technique:
                if hasattr(self.controller, 'setup_impedance_spectroscopy'):
                    method = self.controller.setup_impedance_spectroscopy(
                        begin_frequency=1,
                        end_frequency=10000,
                        dc_potential=potential,
                        ac_amplitude=0.01
                    )
            else:
                # Default เป็น CA
                method = self.controller.setup_chronoamperometry(
                    potential=potential,
                    duration=duration,
                    interval=interval
                )
            
            if method:
                # รันการวัด
                self.controller.run_measurement(method)
                
                # อัพเดท UI
                self.root.after(100, self.on_measurement_complete)
        
        threading.Thread(target=measurement_thread, daemon=True).start()
        
    def on_measurement_complete(self):
        """เรียกเมื่อการวัดเสร็จสิ้น"""
        self.is_measuring = False
        self.measure_btn.config(state=tk.NORMAL)
        self.progress.stop()
        self.update_status("วัดค่าเสร็จสิ้น")
        
        # โหลดข้อมูลไป processor
        self.processor = DataProcessor()
        data = self.controller.get_measurement_data()
        
        if self.processor.load_from_measurement(data):
            # อัพเดทสถิติ
            self.update_statistics()
            
            # วาดกราฟ
            self.plot_data()
            
            messagebox.showinfo("สำเร็จ", f"วัดค่าเสร็จสิ้น ได้รับข้อมูล {len(data)} จุด")
        
    def update_statistics(self):
        """อัพเดทข้อมูลสถิติ"""
        if self.processor and self.processor.data is not None:
            stats = self.processor.calculate_statistics()
            
            self.stats_text.config(state=tk.NORMAL)
            self.stats_text.delete("1.0", tk.END)
            
            stats_str = f"""ค่าเฉลี่ย: {stats['mean']:.6e} A
ส่วนเบี่ยงเบน: {stats['std']:.6e} A
ต่ำสุด: {stats['min']:.6e} A
สูงสุด: {stats['max']:.6e} A
ค่ากลาง: {stats['median']:.6e} A
จำนวน: {stats['count']} จุด"""
            
            self.stats_text.insert("1.0", stats_str)
            self.stats_text.config(state=tk.DISABLED)
            
    def plot_data(self):
        """วาดกราฟข้อมูล"""
        if self.processor and self.processor.data is not None:
            self.ax.clear()
            
            time_col = 'time' if 'time' in self.processor.data.columns else self.processor.data.columns[0]
            current_col = 'current' if 'current' in self.processor.data.columns else self.processor.data.columns[1]
            
            self.ax.plot(
                self.processor.data[time_col],
                self.processor.data[current_col],
                'b-',
                linewidth=1.5
            )
            
            self.ax.set_xlabel("Time (s)")
            self.ax.set_ylabel("Current (A)")
            self.ax.set_title("Measurement Graph")
            self.ax.grid(True, alpha=0.3)
            
            self.canvas.draw()
            
    def refresh_plot(self):
        """รีเฟรชกราฟ"""
        if self.processor and self.processor.data is not None:
            self.plot_data()
            self.update_status("รีเฟรชกราฟแล้ว")
        else:
            messagebox.showwarning("แจ้งเตือน", "ยังไม่มีข้อมูลให้แสดง")
            
    def save_plot(self):
        """บันทึกกราฟ"""
        if self.processor and self.processor.data is not None:
            filename = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG", "*.png"), ("All Files", "*.*")]
            )
            
            if filename:
                self.fig.savefig(filename, dpi=300, bbox_inches='tight')
                self.update_status(f"บันทึกกราฟที่: {filename}")
                messagebox.showinfo("สำเร็จ", "บันทึกกราฟเรียบร้อย")
        else:
            messagebox.showwarning("แจ้งเตือน", "ยังไม่มีข้อมูลให้บันทึก")
            
    def save_data_csv(self):
        """บันทึกข้อมูลเป็น CSV"""
        if self.controller and len(self.controller.measurement_data) > 0:
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV", "*.csv"), ("All Files", "*.*")]
            )
            
            if filename:
                self.controller.save_data(filename)
                self.update_status(f"บันทึกข้อมูลที่: {filename}")
                messagebox.showinfo("สำเร็จ", "บันทึกข้อมูลเรียบร้อย")
        else:
            messagebox.showwarning("แจ้งเตือน", "ยังไม่มีข้อมูลให้บันทึก")
            
    def export_excel(self):
        """ส่งออกข้อมูลเป็น Excel"""
        if self.processor and self.processor.data is not None:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel", "*.xlsx"), ("All Files", "*.*")]
            )
            
            if filename:
                self.processor.export_to_excel(filename)
                self.update_status(f"ส่งออกข้อมูลที่: {filename}")
                messagebox.showinfo("สำเร็จ", "ส่งออกข้อมูลเรียบร้อย")
        else:
            messagebox.showwarning("แจ้งเตือน", "ยังไม่มีข้อมูลให้ส่งออก")
            
    def load_data(self):
        """โหลดข้อมูลจากไฟล์"""
        filename = filedialog.askopenfilename(
            filetypes=[("CSV", "*.csv"), ("All Files", "*.*")]
        )
        
        if filename:
            self.processor = DataProcessor()
            if self.processor.load_from_file(filename):
                self.update_statistics()
                self.plot_data()
                self.update_status(f"โหลดข้อมูลจาก: {filename}")
                messagebox.showinfo("สำเร็จ", "โหลดข้อมูลเรียบร้อย")
            else:
                messagebox.showerror("ข้อผิดพลาด", "ไม่สามารถโหลดข้อมูลได้")
                
    def on_measurement_type_changed(self, event=None):
        """เรียกเมื่อเปลี่ยนประเภทการวัด"""
        technique = self.measurement_type.get()
        
        # แสดง hint สำหรับแต่ละเทคนิค
        hints = {
            "Chronoamperometry": "วัดกระแสที่แรงดันคงที่",
            "Cyclic Voltammetry": "สแกนแรงดันไปกลับ",
            "Linear Sweep": "สแกนแรงดันทิศทางเดียว",
            "Differential Pulse": "พัลส์แบบ differential",
            "Square Wave": "คลื่นสี่เหลี่ยม",
            "Normal Pulse": "พัลส์แบบปกติ",
            "AC Voltammetry": "ใช้ AC signal",
            "Potentiometry": "วัดแรงดัน",
            "Open Circuit": "วัดแรงดันวงจรเปิด",
            "Fast Amperometry": "วัดกระแสเร็ว",
            "Impedance": "วัด impedance"
        }
        
        for key, hint in hints.items():
            if key in technique:
                self.update_status(f"เลือก: {technique} - {hint}")
                break
    
    def update_status(self, message):
        """อัพเดท status bar"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.status_bar.config(text=f"[{timestamp}] {message}")
        
    def on_closing(self):
        """เรียกเมื่อปิดโปรแกรม"""
        if self.is_connected:
            if messagebox.askokcancel("ออกจากโปรแกรม", "ต้องการปิดโปรแกรมและตัดการเชื่อมต่อหรือไม่?"):
                self.connector.disconnect()
                self.root.destroy()
        else:
            self.root.destroy()


def main():
    """ฟังก์ชันหลัก"""
    root = tk.Tk()
    app = BloodMeasurementApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
