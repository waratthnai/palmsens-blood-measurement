"""
สร้าง Icon สำหรับ Android App
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, output_path):
    """สร้าง icon ขนาดต่างๆ"""
    # สร้างภาพพื้นหลัง gradient
    img = Image.new('RGB', (size, size), color='#2196F3')
    draw = ImageDraw.Draw(img)
    
    # วาดวงกลมสีขาว
    margin = size // 6
    draw.ellipse([margin, margin, size-margin, size-margin], 
                 fill='white', outline='#1976D2', width=size//30)
    
    # วาดสัญลักษณ์ ECG
    center_y = size // 2
    points = [
        (size*0.2, center_y),
        (size*0.35, center_y),
        (size*0.4, center_y - size*0.15),
        (size*0.45, center_y + size*0.2),
        (size*0.5, center_y),
        (size*0.65, center_y),
        (size*0.8, center_y)
    ]
    
    draw.line(points, fill='#2196F3', width=size//20)
    
    # บันทึกไฟล์
    img.save(output_path, 'PNG')
    print(f"✅ สร้าง: {output_path} ({size}x{size})")

# สร้าง icon ทุกขนาด
icon_sizes = {
    'mipmap-mdpi': 48,
    'mipmap-hdpi': 72,
    'mipmap-xhdpi': 96,
    'mipmap-xxhdpi': 144,
    'mipmap-xxxhdpi': 192
}

base_path = 'app/src/main/res'

for folder, size in icon_sizes.items():
    # ic_launcher.png
    output_path = os.path.join(base_path, folder, 'ic_launcher.png')
    create_icon(size, output_path)
    
    # ic_launcher_round.png (เหมือนกัน สำหรับ Android 7.1+)
    output_path_round = os.path.join(base_path, folder, 'ic_launcher_round.png')
    create_icon(size, output_path_round)

print("\n🎉 สร้าง icon สำเร็จทั้งหมด!")
print("📱 พร้อมสร้าง Android App ได้เลย!")
