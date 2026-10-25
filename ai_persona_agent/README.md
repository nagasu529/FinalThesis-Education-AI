# AI Persona Agent — Classroom Research Web System

ระบบ AI Persona Agent สำหรับงานวิจัยในชั้นเรียน 5 บท เรื่อง:
> *"การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท"*

---

## 1. ขอบเขตและสถาปัตยกรรม (Architecture & Scope)

- **สถาปัตยกรรม:** FastAPI + OpenAI Agents SDK for Python + Responses API
- **โมเดลหลัก:** `gpt-6.1-sol` (reasoning effort: `medium`); `gpt-6-astra` ใช้เฉพาะ benchmark 9 สถานการณ์ก่อนล็อก
- **3 Pedagogical Personas:**
  1. `foundation_tutor` (`Explain → Example → Check`)
  2. `technician` (`Observe → Check → Test → Verify`)
  3. `troubleshooting_coach` (`Hypothesis → Evidence → Question → Decision`)
- **การจัดสรรบทบาท:** Deterministic Persona Router อิง assignment ล่วงหน้า ไม่สลับ Persona กลางกิจกรรม และไม่ใช้ LLM ตัดสิน
- **เครื่องมือจำกัดขอบเขต:** Read-only Case Evidence Tool จาก Case Bank ที่กำหนดไว้ล่วงหน้าเท่านั้น
- **ฐานข้อมูล:** SQLite พร้อม WAL mode และ export JSONL/CSV พร้อม configuration SHA-256

---

## 2. กฎความปลอดภัยเข้มงวด (Safety & Integrity Rules)

- **ห้ามเก็บข้อมูลส่วนบุคคล (No PII):** ใช้รหัสนามแฝง (Pseudonym Code) เท่านั้น ห้ามบันทึกชื่อจริง รหัสนักศึกษา หรืออีเมล
- **API Key Isolation:** API Key อยู่เฉพาะ server-side environment (`.env`) ห้ามส่งไป client, browser, logs, exports หรือ Git
- **ห้ามเปิดเครื่องมือควบคุม:** ห้ามเปิด Web Search, Shell, Computer Use หรือคำสั่งควบคุมฮาร์ดแวร์จริง
- **ห้ามสร้างผลวิจัยเท็จ (No Fabrication):** ห้ามสร้างคะแนนผู้เรียน ผล IOC หรือความคิดเห็นผู้ทรงคุณวุฒิปลอม
- **การป้องกันข้อมูลวิจัย:** `.env`, `.venv`, ฐานข้อมูล SQLite, logs, exports และเอกสารต้นฉบับไบนารี (`.pdf`, `.docx`) ได้รับการป้องกันผ่าน `.gitignore`

---

## 3. การติดตั้งและใช้งาน (Local Setup)

### 3.1 ข้อกำหนดระบบ
- Python: `>=3.12, <3.14` (ทดสอบกับ Python 3.12.14)
- Local Virtual Environment: `ai_persona_agent/.venv` (ห้ามติดตั้ง global)

### 3.2 ขั้นตอนการติดตั้ง
```bash
cd ai_persona_agent
# สร้าง virtual environment
/path/to/python3.12 -m venv .venv

# ติดตั้ง dependencies
.venv/bin/pip install -e ".[dev]"
```

### 3.3 การรันชุดทดสอบ (Full Test Suite)
```bash
# รันชุดทดสอบทั้งหมด 58 รายการ
.venv/bin/pytest tests/ -v

# รันการทดสอบ Benchmark 9 สถานการณ์มาตรฐาน
.venv/bin/python scripts/run_eval.py

# ตรวจสอบความถูกต้องของ Release Package (Clean-room Audit)
.venv/bin/python scripts/verify_release.py
```

### 3.4 การรันเซิร์ฟเวอร์เว็บแอปพลิเคชัน
```bash
# เริ่มต้นเซิร์ฟเวอร์
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# เข้าใช้งานในบราวเซอร์:
# - หน้าจอผู้เรียน: http://127.0.0.1:8000/student
# - หน้าจอควบคุมผู้สอน: http://127.0.0.1:8000/instructor
```

### 3.5 การส่งออกข้อมูลวิจัย (Research Data Export)
```bash
# ส่งออกข้อมูลสำหรับวิเคราะห์ทางสถิติ (ตัด PII ออกโดยอัตโนมัติ)
.venv/bin/python scripts/export_research_data.py --profile research-analysis
```

---

## 4. แผนผังโฟลเดอร์ (Directory Structure)

```text
ai_persona_agent/
├── pyproject.toml              # Project metadata & dependencies
├── README.md                   # System documentation
├── .env.example                # Safe environment template
├── .venv/                      # Local virtual environment (gitignored)
├── app/                        # Application source code
│   ├── agent_factory.py        # Agent builder
│   ├── agent_runtime.py        # Core execution loop & tool calling
│   ├── case_bank.py            # Case bank & evidence retrieval
│   ├── config_loader.py        # Versioned prompt loader
│   ├── database.py             # SQLite WAL engine
│   ├── domain.py               # Domain contracts & schemas
│   ├── exports.py              # Research export engine (3 profiles)
│   ├── guardrails.py           # PII and safety guardrail checks
│   ├── main.py                 # FastAPI web & API entrypoint
│   ├── models.py               # SQLAlchemy ORM models
│   ├── repository.py           # Data access repositories
│   ├── router.py               # Deterministic persona router
│   ├── settings.py             # Application settings
│   └── web/                    # Static CSS, JS and Jinja2 templates
├── prompts/                    # Versioned system & persona prompts (v1.0)
├── cases/                      # Pre-defined simulation cases (v1.0)
├── evals/                      # 9 benchmark evaluation scenarios
├── scripts/                    # CLI scripts (run_eval, export, verify)
├── doc/                        # Runbook & Data dictionary
├── data/                       # Local SQLite database (gitignored)
└── tests/                      # 58 comprehensive unit & integration tests
```
