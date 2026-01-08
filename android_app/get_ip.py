"""
แสดง IP Address สำหรับแก้ไขใน Android App
"""

import socket

def get_local_ip():
    """หา IP address ของเครื่อง"""
    try:
        # สร้าง socket และเชื่อมต่อกับ Google DNS
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "ไม่พบ IP"

ip = get_local_ip()

print("=" * 60)
print("📱 ข้อมูลสำหรับ Android App")
print("=" * 60)
print()
print(f"🌐 IP Address ของ PC: {ip}")
print()
print("📝 แก้ไขไฟล์: android_app/app/src/main/java/com/palmsens/bloodmeasurement/MainActivity.java")
print()
print("เปลี่ยนบรรทัดที่ 12 เป็น:")
print(f'    private String serverUrl = "http://{ip}:5000";')
print()
print("=" * 60)
print("📋 ขั้นตอนถัดไป:")
print("=" * 60)
print("1. เปิด Android Studio")
print("2. เปิดโปรเจค: android_app")
print("3. แก้ไข MainActivity.java ตามด้านบน")
print("4. Build → Build APK(s)")
print("5. ติดตั้งบนมือถือ")
print()
print("💡 อย่าลืม: มือถือและ PC ต้องอยู่ WiFi เดียวกัน!")
print("=" * 60)
