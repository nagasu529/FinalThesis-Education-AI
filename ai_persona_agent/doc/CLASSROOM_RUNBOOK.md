# คู่มือการติดตั้งและปฏิบัติการในห้องเรียน (Classroom Runbook & Operations Guide)

> **วิจัย:** การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท  
> **ระบบ:** AI Persona Classroom Simulator v1.0  
> **วันที่จัดทำ:** 25 ตุลาคม 2569  

---

## 1. ข้อกำหนดระบบและการเตรียมความพร้อม (System Requirements & Environment)

### 1.1 เซิร์ฟเวอร์แม่ข่ายในห้องปฏิบัติการ (Lab Host Machine)
- **ระบบปฏิบัติการ:** macOS, Linux หรือ Windows 11
- **Python:** เวอร์ชัน 3.12 (เช่น Python 3.12.14)
- **หน่วยความจำ (RAM):** ขั้นต่ำ 8 GB (แนะนำ 16 GB ขึ้นไป)
- **พื้นที่จัดเก็บ:** ขั้นต่ำ 5 GB SSD
- **เครือข่าย:** เชื่อมต่อ Local Area Network (LAN) ของห้องปฏิบัติการคอมพิวเตอร์

### 1.2 เครื่องผู้เรียน (Student Workstations)
- เว็บบราวเซอร์มาตรฐาน (Google Chrome, Microsoft Edge, Safari)
- ไม่ต้องติดตั้งซอฟต์แวร์หรือแพ็กเกจใด ๆ บนเครื่องผู้เรียน

---

## 2. ขั้นตอนการติดตั้งและการตั้งค่า (Installation & Setup)

### 2.1 สร้าง Virtual Environment และติดตั้งระบบ
```bash
cd ai_persona_agent

# 1. ตรวจสอบการใช้งาน Python 3.12
python3.12 --version

# 2. สร้างสภาพแวดล้อมเฉพาะ (ห้ามติดตั้งแบบ Global)
python3.12 -m venv .venv
source .venv/bin/activate

# 3. ติดตั้งแพ็กเกจระบบและเครื่องมือพัฒนา
pip install -e ".[dev]"
```

### 2.2 การกำหนดค่าความปลอดภัย (`.env`)
คัดลอกไฟล์ต้นแบบความปลอดภัย:
```bash
cp .env.example .env
```
กำหนดค่าในไฟล์ `.env`:
```ini
APP_ENV=production
APP_HOST=0.0.0.0
APP_PORT=8000

# กำหนด OpenAI API Key (ใช้เฉพาะ server-side ห้ามส่งให้ผู้เรียน)
OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_API_KEY_HERE

# รหัสผ่านเฉพาะของผู้สอน (Instructor Secret Key)
SESSION_SECRET_KEY=YOUR_SECURE_INSTRUCTOR_PASSWORD_HERE

DEFAULT_MODEL=gpt-6.1-sol
DEFAULT_REASONING_EFFORT=medium
DATABASE_URL=sqlite:///./data/ai_persona.db
```

### 2.3 การเตรียมฐานข้อมูลและการสำรองข้อมูล (Database Initialization & Backup)
```bash
# เตรียมไดเรกทอรีเก็บข้อมูล
mkdir -p data

# ทดสอบรันการตรวจสอบฐานข้อมูล
python -c "from app.database import init_db; init_db(); print('Database ready!')"

# คำสั่งสำรองฐานข้อมูลก่อนเริ่มคาบเรียน
cp data/ai_persona.db data/ai_persona_backup_$(date +%Y%m%d_%H%M%S).db
```

---

## 3. ขั้นตอนการเริ่มระบบและการปฏิบัติการในชั้นเรียน (Classroom Operating Procedures)

### 3.1 การรันระบบเซิร์ฟเวอร์
```bash
# รันเซิร์ฟเวอร์แบบ Production ผ่าน Uvicorn
.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 1
```

### 3.2 การเปิดหน้าควบคุมสำหรับผู้สอน (Instructor Dashboard)
1. ผู้สอนเปิดเบราว์เซอร์ไปยัง: `http://localhost:8000/instructor`
2. ใส่รหัสผู้สอน (ตรงกับ `SESSION_SECRET_KEY` ใน `.env`)
3. **เปิดกิจกรรม (Open Activity):**
   - เลือกกรณีปัญหา (Case): `no_display_ram`, `dhcp_ip`, หรือ `dns_gateway`
   - เลือกโหมดกิจกรรม (Activity Mode): `learning` สำหรับการฝึกปฏิบัติ หรือ `baseline` / `post` / `transfer` สำหรับการประเมิน
4. **การกำหนดบทบาทพิเศษ (Teacher Override):**
   - หากผู้เรียนมีผลการประเมินที่ต้องการการปรับปรุงเฉพาะ สามารถกำหนดบทบาท Persona แบบเจาะจงพร้อมระบุเหตุผลเชิงการสอนได้

### 3.3 การเข้าใช้งานของผู้เรียน (Student Access Protocol)
1. ผู้เรียนเปิดเบราว์เซอร์ไปยัง: `http://<IP_ของเครื่องแม่ข่าย>:8000/student`
2. ผู้เรียนกรอกรหัสนามแฝง (เช่น `STD_01`, `STD_02`) ที่ผู้สอนแจกให้ตามบัญชีสุ่ม
3. **ข้อตกลงจริยธรรม:** หน้าจอจะแสดงแถบเตือนชัดเจน ห้ามกรอกชื่อ-สกุลจริง รหัสนักศึกษา หรือเบอร์โทรศัพท์ลงในระบบเด็ดขาด

---

## 4. แผนรองรับเหตุขัดข้องและฉุกเฉิน (Incident & Emergency Response)

| สถานการณ์ขัดข้อง | ผลกระทบ | วิธีการรับมือและการแก้ไข |
| :--- | :--- | :--- |
| **ผู้เรียนกรอกข้อมูลส่วนบุคคล (PII)** | ข้อความถูกบล็อก | Guardrail ตรวจจับอัตโนมัติ ส่งข้อความเตือนผู้เรียน และบันทึก incident ในระบบโดยไม่บันทึก PII ลง DB |
| **เกิดเหตุการณ์ไม่พึงประสงค์ในห้องเรียน** | จำเป็นต้องหยุดการเรียนรู้ | ผู้สอนกดปุ่ม **"หยุดทุกเซสชันฉุกเฉิน (Stop All)"** ในหน้า Instructor Dashboard ระบบจะปิดเซสชันทั้งหมดทันที |
| **สัญญาณอินเทอร์เน็ตหลุด / API Timeout** | โมเดลไม่ตอบสนอง | ระบบแสดง Fallback ภาษาไทย: *"ขณะนี้ระบบตอบสนองช้ากว่าปกติ กรุณาลองใหม่อีกครั้ง หรือสอบถามผู้สอนครับ"* |
| **API ติด Rate Limit (429)** | ตอบกลับล่าช้า | ระบบแสดงข้อความแจ้งเตือนผู้เรียนให้รอ 30 วินาที และระบบไม่แครช |
| **ผู้เรียนพยายามใช้ AI ระหว่างการสอบ** | ละเมิดระเบียบวิธีวิจัย | ระบบปฏิเสธคำขอด้วย HTTP 403 Forbidden ทันทีที่ระดับ Server-side |

---

## 5. การส่งออกข้อมูลวิจัยและการปิดระบบ (Data Export & Post-Lab Protocol)

### 5.1 การส่งออกข้อมูลวิจัย (Research Data Export)
หลังสิ้นสุดคาบเรียน ให้ผู้สอนดำเนินการส่งออกข้อมูลทันที:
```bash
# ส่งออกข้อมูลสำหรับวิเคราะห์ทางสถิติ (PII Redacted)
.venv/bin/python scripts/export_research_data.py --profile research-analysis --output-dir ./exports/cycle_1

# ตรวจสอบความถูกต้องของ Release Bundle
.venv/bin/python scripts/verify_release.py
```

### 5.2 ตรวจสอบไฟล์ส่งมอบ
ตรวจสอบว่ามีไฟล์ครบถ้วนใน `./exports/cycle_1`:
- `transcripts.jsonl` (ประวัติการสนทนาที่ไม่มี PII)
- `events.csv` (ตารางสรุปเซสชัน)
- `incidents.csv` (บันทึกเหตุการณ์ความปลอดภัย)
- `config_manifest.json` (ข้อมูล Provenance และ Hash ของ Prompt/Case)
- `checksums.sha256` (รหัสตรวจสอบความถูกต้องของไฟล์)

### 5.3 การปิดระบบและการเก็บรักษาข้อมูล
1. หยุดการทำงานของเซิร์ฟเวอร์ (`Ctrl + C`)
2. คัดลอกโฟลเดอร์ `exports/` ไปยังอุปกรณ์จัดเก็บข้อมูลสำรองที่เข้ารหัส
3. ไม่อนุญาตให้เผยแพร่ไฟล์ `data/ai_persona.db` ในที่สาธารณะ
