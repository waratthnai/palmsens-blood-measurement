"""
Flask Web App for PalmSens Blood Measurement
รองรับการใช้งานบนมือถือ (Mobile-Responsive)
รองรับ API สำหรับแอพ Android
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
import os

# เพิ่ม path ไปยังโมดูลหลัก - ใช้ absolute path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.data_processor import DataProcessor
from api_endpoints import api_bp

app = Flask(__name__)
CORS(app)  # เปิดใช้ CORS สำหรับ API และแอพ Android

# Register API blueprint สำหรับ Android app
app.register_blueprint(api_bp)

# Global variables
connector = None
controller = None
data_processor = DataProcessor()
is_mock_mode = True
measurement_running = False

# ตรวจสอบว่าต้องการบังคับใช้ Mock หรือไม่
FORCE_MOCK = os.getenv('FORCE_MOCK_MODE', 'false').lower() == 'true'

# Import connector และ controller
PalmSensConnector = None
MeasurementController = None

try:
    if FORCE_MOCK:
        raise ImportError("Forced Mock Mode")
    
    from src.palmsens_connector import PalmSensConnector as RealConnector, PALMSENS_AVAILABLE
    from src.measurement import MeasurementController as RealController, SDK_LOADED
    
    if PALMSENS_AVAILABLE:
        PalmSensConnector = RealConnector
        MeasurementController = RealController
        is_mock_mode = False
        if SDK_LOADED:
            print("✅ Web App: ใช้ PalmSens SDK (.NET)")
        else:
            print("✅ Web App: ใช้ PalmSens Serial Mode")
    else:
        raise ImportError("PalmSens not available")
        
except ImportError as e:
    print(f"⚠️ Web App: ใช้ Mock mode ({e})")
    from tests.mock_palmsens import MockPalmSensConnector, MockMeasurementController
    PalmSensConnector = MockPalmSensConnector
    MeasurementController = MockMeasurementController
    is_mock_mode = True


@app.route('/')
def index():
    """หน้าหลัก"""
    return render_template('index.html')


@app.route('/api/status')
def get_status():
    """ตรวจสอบสถานะการเชื่อมต่อ"""
    global connector, is_mock_mode
    
    if connector is None:
        return jsonify({
            'connected': False,
            'mode': 'disconnected',
            'device_info': None
        })
    
    return jsonify({
        'connected': connector.is_connected,
        'mode': 'mock' if is_mock_mode else 'real',
        'device_info': connector.get_device_info() if connector.is_connected else None,
        'measuring': measurement_running
    })


@app.route('/api/connect', methods=['POST'])
def connect_device():
    """เชื่อมต่อกับเครื่อง (Auto-detect Real/Mock)"""
    global connector, controller
    
    try:
        print("\n" + "="*60)
        print("📡 API: /api/connect - เริ่มเชื่อมต่อ")
        print("="*60)
        
        # ใช้ connector ที่ถูก import มา
        connector = PalmSensConnector()
        print(f"✅ สร้าง PalmSensConnector แล้ว")
        
        success = connector.connect()
        print(f"📊 ผลการเชื่อมต่อ: {success}")
        
        if success:
            controller = MeasurementController(connector)
            mode_text = "Mock Mode" if is_mock_mode else "Real Device"
            
            print(f"✅ เชื่อมต่อสำเร็จ: {mode_text}")
            print(f"📱 อุปกรณ์: {connector.get_device_info()}")
            print("="*60 + "\n")
            
            return jsonify({
                'status': 'success',
                'message': f'เชื่อมต่อสำเร็จ ({mode_text})',
                'device_info': connector.get_device_info(),
                'is_mock': is_mock_mode
            })
        else:
            print(f"❌ เชื่อมต่อล้มเหลว")
            print("="*60 + "\n")
            return jsonify({
                'status': 'error',
                'message': 'ไม่พบอุปกรณ์ PalmSens (ตรวจสอบ USB)'
            }), 500
            
    except Exception as e:
        print(f"❌ Exception ในการเชื่อมต่อ: {e}")
        import traceback
        traceback.print_exc()
        print("="*60 + "\n")
        return jsonify({
            'status': 'error',
            'message': f'เกิดข้อผิดพลาด: {str(e)}'
        }), 500


@app.route('/api/disconnect', methods=['POST'])
def disconnect_device():
    """ตัดการเชื่อมต่อ"""
    global connector, controller
    
    try:
        if connector:
            connector.disconnect()
            connector = None
            controller = None
        
        return jsonify({
            'status': 'success',
            'message': 'ตัดการเชื่อมต่อแล้ว'
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'เกิดข้อผิดพลาด: {str(e)}'
        }), 500


@app.route('/api/techniques')
def get_techniques():
    """รายการเทคนิคการวัด"""
    techniques = [
        {'id': 'CA', 'name': 'Chronoamperometry', 'description': 'วัดกระแสที่แรงดันคงที่'},
        {'id': 'CV', 'name': 'Cyclic Voltammetry', 'description': 'สแกนแรงดันไปกลับ'},
        {'id': 'LSV', 'name': 'Linear Sweep Voltammetry', 'description': 'สแกนแรงดันทิศทางเดียว'},
        {'id': 'DPV', 'name': 'Differential Pulse Voltammetry', 'description': 'พัลส์แบบ differential'},
        {'id': 'SWV', 'name': 'Square Wave Voltammetry', 'description': 'คลื่นสี่เหลี่ยม'},
        {'id': 'NPV', 'name': 'Normal Pulse Voltammetry', 'description': 'พัลส์แบบปกติ'},
        {'id': 'ACV', 'name': 'AC Voltammetry', 'description': 'ใช้ AC signal'},
        {'id': 'POT', 'name': 'Potentiometry', 'description': 'วัดแรงดัน'},
        {'id': 'OCP', 'name': 'Open Circuit Potentiometry', 'description': 'วัดแรงดันวงจรเปิด'},
        {'id': 'FAM', 'name': 'Fast Amperometry', 'description': 'วัดกระแสเร็ว'},
        {'id': 'EIS', 'name': 'Impedance Spectroscopy', 'description': 'วัด impedance'}
    ]
    
    return jsonify(techniques)


@app.route('/api/measurement/start', methods=['POST'])
def start_measurement():
    """เริ่มการวัด"""
    global controller, measurement_running, data_processor
    
    if not controller:
        return jsonify({
            'status': 'error',
            'message': 'กรุณาเชื่อมต่อเครื่องก่อน'
        }), 400
    
    try:
        data = request.json
        technique = data.get('technique', 'CA')
        params = data.get('parameters', {})
        
        measurement_running = True
        
        # ตั้งค่า method ตามเทคนิค
        if technique == 'CA':
            method = controller.setup_chronoamperometry(
                potential=params.get('potential', 0.5),
                duration=params.get('duration', 10),
                interval=params.get('interval', 0.1)
            )
        elif technique == 'CV':
            method = controller.setup_cyclic_voltammetry(
                begin_potential=params.get('begin_potential', -0.5),
                end_potential=params.get('end_potential', 0.5),
                scan_rate=params.get('scan_rate', 0.1),
                num_cycles=params.get('num_cycles', 1)
            )
        else:
            # Default เป็น CA
            method = controller.setup_chronoamperometry()
        
        # รันการวัด
        controller.run_measurement(method)
        
        # บันทึกข้อมูล
        measurement_data = controller.get_measurement_data()
        data_processor.load_from_measurement(measurement_data)
        
        measurement_running = False
        
        return jsonify({
            'status': 'success',
            'message': 'วัดค่าเสร็จสิ้น',
            'data_points': len(measurement_data)
        })
        
    except Exception as e:
        measurement_running = False
        return jsonify({
            'status': 'error',
            'message': f'เกิดข้อผิดพลาด: {str(e)}'
        }), 500


@app.route('/api/data/latest')
def get_latest_data():
    """ดึงข้อมูลล่าสุด"""
    global data_processor
    
    if data_processor.data is None or data_processor.data.empty:
        return jsonify({
            'status': 'error',
            'message': 'ไม่มีข้อมูล'
        }), 404
    
    # แปลงข้อมูลเป็น JSON
    data_dict = {
        'time': data_processor.data['time'].tolist(),
        'current': data_processor.data['current'].tolist()
    }
    
    if 'potential' in data_processor.data.columns:
        data_dict['potential'] = data_processor.data['potential'].tolist()
    
    return jsonify({
        'status': 'success',
        'data': data_dict
    })


@app.route('/api/data/statistics')
def get_statistics():
    """คำนวณสถิติข้อมูล"""
    global data_processor
    
    if data_processor.data is None or data_processor.data.empty:
        return jsonify({
            'status': 'error',
            'message': 'ไม่มีข้อมูล'
        }), 404
    
    try:
        stats = data_processor.calculate_statistics()
        
        return jsonify({
            'status': 'success',
            'statistics': stats
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'เกิดข้อผิดพลาด: {str(e)}'
        }), 500


@app.route('/api/data/export', methods=['POST'])
def export_data():
    """ส่งออกข้อมูลเป็น Excel"""
    global data_processor
    
    if data_processor.data is None or data_processor.data.empty:
        return jsonify({
            'status': 'error',
            'message': 'ไม่มีข้อมูล'
        }), 404
    
    try:
        data = request.json
        filename = data.get('filename', 'measurement_data.xlsx')
        
        # ตรวจสอบว่ามี path ไหม
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
        
        filepath = os.path.join('..', 'data', filename)
        data_processor.export_to_excel(filepath)
        
        return jsonify({
            'status': 'success',
            'message': f'บันทึกไฟล์: {filename}',
            'filepath': filepath
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'เกิดข้อผิดพลาด: {str(e)}'
        }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("🌐 PalmSens Web App")
    print("=" * 60)
    print("\n📱 เปิดบนมือถือ:")
    print("   1. เชื่อม WiFi เดียวกับ PC นี้")
    print("   2. เปิด browser ไปที่:")
    
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print(f"      http://{local_ip}:5000")
    print(f"      หรือ http://localhost:5000")
    
    print("\n💻 บน PC:")
    print("      http://localhost:5000")
    print("\n" + "=" * 60)
    print()
    
    app.run(host='0.0.0.0', port=5000, debug=False)
