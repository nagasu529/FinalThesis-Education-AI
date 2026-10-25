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

### 3.3 การรันชุดทดสอบ (Focused Tests)
```bash
.venv/bin/pytest tests/test_bootstrap.py -v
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
│   └── __init__.py
├── prompts/                    # Versioned system & persona prompts
├── cases/                      # Pre-defined simulation cases & evidence allowlist
├── evals/                      # 9 benchmark evaluation scenarios
├── data/                       # Local SQLite database & export storage (gitignored)
└── tests/                      # Unit & integration tests
    └── test_bootstrap.py
```
