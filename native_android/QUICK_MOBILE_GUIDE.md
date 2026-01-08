# 📱 Quick Guide: รันบนโทรศัพท์ + เสียบอุปกรณ์

## ⚡ ทำอย่างรวดเร็ว (5 ขั้นตอน)

### 1️⃣ ซื้อ USB OTG Adapter
- USB-C to USB-A (ถ้าโทรศัพท์ใช้ USB-C)
- ราคา 50-200 บาท

### 2️⃣ Build APK
```powershell
cd C:\Users\warat\Documents\project_t_oak\native_android
.\build_for_mobile.ps1
```

### 3️⃣ เปิด USB Debugging
- Settings → About Phone → แตะ Build Number 7 ครั้ง
- Settings → Developer Options → USB Debugging (เปิด)
- เสียบโทรศัพท์เข้า PC

### 4️⃣ ติดตั้งแอพ
APK จะติดตั้งอัตโนมัติ (จากสคริปต์)

### 5️⃣ ใช้งาน
1. เสียบ **USB OTG** → โทรศัพท์
2. เสียบ **PalmSens** → USB OTG
3. เปิดแอพ **PalmSens Blood Measurement**
4. อนุญาต **USB Permission**
5. กด **Scan Devices**
6. เลือกอุปกรณ์ → เชื่อมต่อ
7. เริ่มวัดค่า!

---

## 🔌 USB OTG คืออะไร?

**USB OTG (On-The-Go)** = ตัวแปลงให้โทรศัพท์เชื่อมต่ออุปกรณ์ USB ได้

```
โทรศัพท์ <--[USB OTG Adapter]--> PalmSens
```

**ตัวอย่าง:**
- Type-C OTG: ด้านหนึ่ง USB-C (เสียบโทรศัพท์), อีกด้าน USB-A (เสียบ PalmSens)
- ซื้อได้ที่: ร้านคอมพิวเตอร์, Shopee, Lazada

---

## ✅ ข้อดีการใช้บนโทรศัพท์

- ✅ **ไม่ต้องพก PC** - เบาและพกพาง่าย
- ✅ **ใช้ได้ทันที** - ไม่ต้องเปิดคอมพิวเตอร์
- ✅ **ไม่ต้อง WiFi** - ทำงานแบบ offline
- ✅ **Real-time ทันที** - ไม่มี network delay
- ✅ **ประหยัดไฟ** - ใช้แบตโทรศัพท์

---

## 🆚 Native App vs Web App

| | Native App | Web App |
|---|---|---|
| **การเชื่อมต่อ** | USB OTG โดยตรง | ผ่าน PC + WiFi |
| **ต้องการ PC** | ❌ ไม่ต้อง | ✅ ต้องรัน Server |
| **ความเร็ว** | ⚡ เร็วมาก | 🐢 ขึ้นกับเน็ต |
| **พกพา** | 📱 สะดวกมาก | 💻 ต้องพก PC |

**สรุป: ใช้ Native App ถ้าต้องการพกพา!**

---

## ❓ FAQ

### Q: โทรศัพท์ต้องรูท (Root) ไหม?
**A:** ไม่ต้อง! ใช้งานได้เลยโดยไม่ต้อง root

### Q: ต้องมี Internet ไหม?
**A:** ไม่ต้อง! ใช้งานแบบ offline ได้

### Q: ทำไมไม่เห็นอุปกรณ์?
**A:** 
1. ตรวจสอบ USB OTG Adapter ใช้งานได้ (ลองเสียบ Flash Drive)
2. PalmSens เปิดอยู่
3. อนุญาต USB Permission แล้ว

### Q: โทรศัพท์รองรับ USB OTG ไหม?
**A:** ทดสอบด้วยการเสียบ USB Flash Drive:
- เห็นไฟล์ = รองรับ ✅
- ไม่เห็น = ไม่รองรับ ❌

---

## 📞 ติดปัญหา?

ดูคู่มือฉบับเต็ม: [MOBILE_USAGE_GUIDE.md](MOBILE_USAGE_GUIDE.md)

หรือติดต่อผม!
