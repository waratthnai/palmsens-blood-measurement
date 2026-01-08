"""
Test Serial Port Detection
"""
import serial.tools.list_ports

print("=" * 60)
print("🔌 Serial Port Detection Test")
print("=" * 60)

ports = list(serial.tools.list_ports.comports())

if len(ports) > 0:
    print(f"\n✅ พบ Serial Device: {len(ports)} อุปกรณ์\n")
    
    for i, port in enumerate(ports):
        print(f"{i+1}. {port.description}")
        print(f"   Port: {port.device}")
        print(f"   Manufacturer: {port.manufacturer}")
        print(f"   Serial Number: {port.serial_number}")
        if port.vid and port.pid:
            print(f"   VID:PID: {hex(port.vid)}:{hex(port.pid)}")
        print()
else:
    print("\n⚠️ ไม่พบ Serial Device")
    print("กรุณาเสียบอุปกรณ์ USB Serial")

print("=" * 60)
