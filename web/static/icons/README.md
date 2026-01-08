# สร้าง Icons สำหรับ PWA

จำเป็นต้องสร้าง icon ขนาด 192x192 และ 512x512 pixels

## วิธีสร้าง:

### 1. ใช้ออนไลน์ (ง่ายที่สุด)
- ไปที่: https://www.pwabuilder.com/imageGenerator
- Upload logo หรือ icon ของคุณ
- ดาวน์โหลด icon ทุกขนาด
- ใส่ไฟล์ลงใน `web/static/icons/`

### 2. ใช้ Python PIL (ถ้ามี icon ตั้งต้น)
```python
from PIL import Image, ImageDraw, ImageFont

# สร้าง icon แบบง่าย
def create_icon(size, filename):
    img = Image.new('RGB', (size, size), color='#4CAF50')
    draw = ImageDraw.Draw(img)
    
    # วงกลมสีขาว
    margin = size // 6
    draw.ellipse([margin, margin, size-margin, size-margin], 
                 fill='white', outline='#2E7D32', width=size//20)
    
    # สัญลักษณ์หยด (blood drop)
    center_x = size // 2
    center_y = size // 2
    drop_size = size // 3
    
    # วาดรูปหยด
    points = [
        (center_x, center_y - drop_size),  # top
        (center_x - drop_size//2, center_y + drop_size//3),  # bottom left
        (center_x + drop_size//2, center_y + drop_size//3),  # bottom right
    ]
    draw.polygon(points, fill='#E53935')
    
    img.save(filename)
    print(f'✅ Created {filename}')

# สร้าง icons
create_icon(192, 'web/static/icons/icon-192.png')
create_icon(512, 'web/static/icons/icon-512.png')
create_icon(96, 'web/static/icons/measure-96.png')
```

### 3. ใช้ Figma/Canva
- สร้างดีไซน์ 512x512 px
- Export เป็น PNG
- ใช้เครื่องมือย่อขนาด: https://www.iloveimg.com/resize-image

## ไฟล์ที่ต้องมี:
- `icon-192.png` (192x192 px)
- `icon-512.png` (512x512 px)
- `measure-96.png` (96x96 px) - optional

## สีที่แนะนำ:
- Primary: #4CAF50 (เขียว)
- Secondary: #2E7D32 (เขียวเข้ม)
- Accent: #E53935 (แดง - เลือด)
