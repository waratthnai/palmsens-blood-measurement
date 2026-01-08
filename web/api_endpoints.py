"""
Flask API endpoints for receiving measurement data from Android app
"""
from flask import Blueprint, request, jsonify
from datetime import datetime
import json
import os

api_bp = Blueprint('api', __name__)

# Storage directory for measurements
MEASUREMENTS_DIR = 'data/measurements'
os.makedirs(MEASUREMENTS_DIR, exist_ok=True)

@api_bp.route('/api/status', methods=['GET'])
def get_status():
    """
    Health check endpoint
    """
    return jsonify({
        'status': 'ok',
        'version': '1.0.0',
        'timestamp': int(datetime.now().timestamp() * 1000)
    })

@api_bp.route('/api/measurements', methods=['POST'])
def upload_measurement():
    """
    Receive measurement data from Android app
    
    Expected JSON format:
    {
        "timestamp": 1704412800000,
        "technique": "CHRONOAMPEROMETRY",
        "deviceName": "/dev/bus/usb/001/002",
        "deviceSerialNumber": "DN9748R9A",
        "parameters": {
            "potential": -0.5,
            "duration": 10.0,
            "interval": 0.01
        },
        "dataPoints": [
            {"voltage": -0.5, "current": 1.23e-6, "time": 0.0},
            {"voltage": -0.5, "current": 1.25e-6, "time": 0.01},
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': 'No data provided'
            }), 400
        
        # Validate required fields
        required_fields = ['timestamp', 'technique', 'deviceName', 'parameters', 'dataPoints']
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            return jsonify({
                'success': False,
                'message': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        # Generate unique measurement ID
        timestamp = data['timestamp']
        technique = data['technique']
        measurement_id = f"{technique}_{timestamp}"
        
        # Save measurement data to JSON file
        filename = os.path.join(MEASUREMENTS_DIR, f"{measurement_id}.json")
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        # Also save as CSV for easy analysis
        csv_filename = os.path.join(MEASUREMENTS_DIR, f"{measurement_id}.csv")
        save_as_csv(data, csv_filename)
        
        print(f"✅ Received measurement: {technique} with {len(data['dataPoints'])} data points")
        print(f"   Device: {data['deviceName']}")
        print(f"   Saved to: {filename}")
        
        return jsonify({
            'success': True,
            'message': 'Measurement received successfully',
            'measurementId': measurement_id
        })
    
    except Exception as e:
        print(f"❌ Error processing measurement: {str(e)}")
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500

def save_as_csv(data, filename):
    """
    Save measurement data as CSV file
    """
    try:
        import csv
        
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Write header
            writer.writerow(['Time (s)', 'Voltage (V)', 'Current (A)'])
            
            # Write data points
            for point in data['dataPoints']:
                writer.writerow([
                    point['time'],
                    point['voltage'],
                    point['current']
                ])
        
        print(f"   CSV saved to: {filename}")
        
    except Exception as e:
        print(f"⚠️  Could not save CSV: {str(e)}")

@api_bp.route('/api/measurements', methods=['GET'])
def list_measurements():
    """
    List all stored measurements
    """
    try:
        measurements = []
        
        for filename in os.listdir(MEASUREMENTS_DIR):
            if filename.endswith('.json'):
                filepath = os.path.join(MEASUREMENTS_DIR, filename)
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    measurements.append({
                        'id': filename.replace('.json', ''),
                        'timestamp': data.get('timestamp'),
                        'technique': data.get('technique'),
                        'deviceName': data.get('deviceName'),
                        'dataPointCount': len(data.get('dataPoints', []))
                    })
        
        # Sort by timestamp (newest first)
        measurements.sort(key=lambda x: x['timestamp'], reverse=True)
        
        return jsonify({
            'success': True,
            'count': len(measurements),
            'measurements': measurements
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error listing measurements: {str(e)}'
        }), 500

@api_bp.route('/api/measurements/<measurement_id>', methods=['GET'])
def get_measurement(measurement_id):
    """
    Get specific measurement by ID
    """
    try:
        filename = os.path.join(MEASUREMENTS_DIR, f"{measurement_id}.json")
        
        if not os.path.exists(filename):
            return jsonify({
                'success': False,
                'message': 'Measurement not found'
            }), 404
        
        with open(filename, 'r') as f:
            data = json.load(f)
        
        return jsonify({
            'success': True,
            'measurement': data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error retrieving measurement: {str(e)}'
        }), 500
