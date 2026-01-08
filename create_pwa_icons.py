"""
สคริปต์สร้าง Icons สำหรับ PWA
"""

from PIL import Image, ImageDraw

def create_icon(size, filename):
    """สร้าง icon รูปหยดเลือด"""
    img = Image.new('RGB', (size, size), color='#4CAF50')
    draw = ImageDraw.Draw(img)
    
    # วงกลมพื้นหลังสีขาว
    margin = size // 6
    draw.ellipse([margin, margin, size-margin, size-margin], 
                 fill='white', outline='#2E7D32', width=max(1, size//40))
    
    # สัญลักษณ์หยดเลือด
    center_x = size // 2
    center_y = size // 2
    drop_size = size // 3
    
    # วาดรูปหยดแบบง่าย
    # วงกลม + สามเหลี่ยม
    circle_y = center_y + drop_size // 4
    circle_r = drop_size // 2
    draw.ellipse(
        [center_x - circle_r, circle_y - circle_r, 
         center_x + circle_r, circle_y + circle_r],
        fill='#E53935'
    )
    
    # ปลายแหลม
    points = [
        (center_x, center_y - drop_size//2),  # top
        (center_x - circle_r//2, circle_y),   # left
        (center_x + circle_r//2, circle_y),   # right
    ]
    draw.polygon(points, fill='#E53935')
    
    img.save(filename)
    print(f'✅ สร้าง {filename} สำเร็จ ({size}x{size})')

if __name__ == '__main__':
    import os
    
    # สร้างโฟลเดอร์ถ้ายังไม่มี
    os.makedirs('web/static/icons', exist_ok=True)
    
    print("🎨 กำลังสร้าง Icons สำหรับ PWA...")
    
    # สร้าง icons ทุกขนาด
    create_icon(192, 'web/static/icons/icon-192.png')
    create_icon(512, 'web/static/icons/icon-512.png')
    create_icon(96, 'web/static/icons/measure-96.png')
    
    print("\n✅ สร้าง Icons เสร็จสมบูรณ์!")
    print("\n📋 ถัดไป:")
    print("   1. รัน Web App: cd web && python app.py")
    print("   2. เปิดใน Chrome/Edge บนมือถือ")
    print("   3. คลิก '📱 ติดตั้งบนมือถือ' หรือ 'Add to Home Screen'")
