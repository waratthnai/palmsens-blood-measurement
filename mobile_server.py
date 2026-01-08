"""
Mobile Flask Server
รัน Server บนมือถือเพื่อเข้าถึงอุปกรณ์ USB Serial ที่เสียบอยู่
"""

from flask import Flask, jsonify, request
import serial
import serial.tools.list_ports
import json
import time
import numpy as np
from datetime import datetime

app = Flask(__name__)

# Global variables
device_connection = None
is_connected = False
measurement_running = False
measurement_data = []

@app.route('/api/devices', methods=['GET'])
def get_devices():
    """ค้นหาอุปกรณ์ Serial ที่เชื่อมต่ออยู่"""
    try:
        ports = list(serial.tools.list_ports.comports())
        devices = []
        
        for i, port in enumerate(ports):
            devices.append({
                'index': i,
                'name': f"{port.description} ({port.device})",
                'device': port.device,
                'description': port.description,
                'manufacturer': port.manufacturer,
                'vid': port.vid,
                'pid': port.pid
            })
        
        return jsonify({
            'success': True,
            'devices': devices,
            'count': len(devices)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/connect', methods=['POST'])
def connect_device():
    """เชื่อมต่อกับอุปกรณ์ Serial"""
    global device_connection, is_connected
    
    try:
        data = request.get_json()
        device_index = data.get('device_index', 0)
        
        ports = list(serial.tools.list_ports.comports())
        
        if device_index >= len(ports):
            return jsonify({
                'success': False,
                'error': 'Device index out of range'
            }), 400
        
        port_info = ports[device_index]
        
        # เชื่อมต่อ Serial (ปรับ baudrate ตามอุปกรณ์)
        device_connection = serial.Serial(
            port=port_info.device,
            baudrate=115200,  # PalmSens มักใช้ 115200
            timeout=1
        )
        
        is_connected = True
        
        return jsonify({
            'success': True,
            'device': {
                'name': f"{port_info.description} ({port_info.device})",
                'manufacturer': port_info.manufacturer,
                'type': 'PalmSens Device',
                'connection_type': 'USB Serial'
            }
        })
        
    except Exception as e:
        is_connected = False
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/disconnect', methods=['POST'])
def disconnect_device():
    """ตัดการเชื่อมต่อ"""
    global device_connection, is_connected
    
    try:
        if device_connection:
            device_connection.close()
        device_connection = None
        is_connected = False
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/status', methods=['GET'])
def get_status():
    """ตรวจสอบสถานะ"""
    return jsonify({
        'connected': is_connected,
        'measuring': measurement_running,
        'data_points': len(measurement_data)
    })

@app.route('/api/measure', methods=['POST'])
def start_measurement():
    """เริ่มการวัดค่า"""
    global measurement_running, measurement_data
    
    if not is_connected:
        return jsonify({
            'success': False,
            'error': 'Device not connected'
        }), 400
    
    try:
        data = request.get_json()
        technique = data.get('technique', 'CA')
        parameters = data.get('parameters', {})
        
        measurement_running = True
        measurement_data = []
        
        # ส่งคำสั่งไปยังอุปกรณ์
        command = f"MEASURE:{technique}\n"
        device_connection.write(command.encode())
        
        # อ่านข้อมูลกลับมา
        duration = parameters.get('duration', 10)
        interval = parameters.get('interval', 0.1)
        num_points = int(duration / interval)
        
        for i in range(num_points):
            # อ่านข้อมูลจาก Serial
            if device_connection.in_waiting > 0:
                line = device_connection.readline().decode().strip()
                try:
                    # Parse ข้อมูล (format: time,current)
                    parts = line.split(',')
                    if len(parts) >= 2:
                        measurement_data.append({
                            'time': float(parts[0]),
                            'current': float(parts[1]),
                            'timestamp': datetime.now().isoformat()
                        })
                except:
                    pass
            
            time.sleep(interval)
        
        measurement_running = False
        
        return jsonify({
            'success': True,
            'data': measurement_data,
            'count': len(measurement_data)
        })
        
    except Exception as e:
        measurement_running = False
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/data', methods=['GET'])
def get_data():
    """ดึงข้อมูลการวัด"""
    return jsonify({
        'success': True,
        'data': measurement_data,
        'count': len(measurement_data)
    })

if __name__ == '__main__':
    print("=" * 60)
    print("📱 PalmSens Mobile Server")
    print("=" * 60)
    print("\nรัน Server บนมือถือเพื่อเข้าถึงอุปกรณ์ USB")
    print("Server จะรันที่: http://0.0.0.0:5000")
    print("\nวิธีใช้งาน:")
    print("1. ติดตั้ง Termux หรือ QPython บนมือถือ Android")
    print("2. ติดตั้ง packages: pip install flask pyserial numpy")
    print("3. รันไฟล์นี้: python mobile_server.py")
    print("4. เปิด browser ไปที่: http://localhost:5000")
    print("=" * 60)
    print()
    
    app.run(host='0.0.0.0', port=5000, debug=False)
