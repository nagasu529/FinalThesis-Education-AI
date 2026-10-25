# Task 2 Implementation Log: Domain Contracts, Versioned Prompts and Configuration Hashes

**Project:** AI Persona Classroom Research  
**Task:** Task 2 — Domain Contracts, Versioned Prompts and Configuration Hashes (Milestone 2)  
**Date:** 2026-10-25  
**Executor:** Implementation Subagent  
**Status:** Completed  

---

## 1. วัตถุประสงค์และขอบเขต (Objectives & Scope)

สร้าง Domain Data Models, ระบบโหลดและตรวจสอบความถูกต้องของ Configuration/Prompt พร้อมฟังก์ชันสร้าง Checksum (SHA-256) และร่างไฟล์ Prompt ทั้ง 4 ฉบับตามระเบียบวิธีวิจัยที่ล็อกไว้ โดยยังทำงานแบบ **Offline 100% (ไม่เรียก Live API)**

---

## 2. บันทึกกระบวนการ TDD (TDD Execution Record)

### 2.1 Failing Tests (RED Phase)
- **สร้างไฟล์ทดสอบ:**
  - `ai_persona_agent/tests/test_persona_contracts.py` (ตรวจสอบ Enums `PersonaId`, `RunMode`, `ActivityMode`, `ReasoningEffort`, `ModelContract`, `PromptBundle`)
  - `ai_persona_agent/tests/test_config_loader.py` (ตรวจสอบ `sha256_text()`, การโหลด Bundle 3 Personas, และ Fail-closed เมื่อเวอร์ชันไม่ถูกต้อง)
- **คำสั่งรัน:** `.venv/bin/pytest tests/test_persona_contracts.py tests/test_config_loader.py -v`
- **ผลลัพธ์:** ล้มเหลว 2 รายการตามคาดหมาย (RED) เนื่องจากยังไม่มีโมดูล `app.domain` และ `app.config_loader`:
  - `ModuleNotFoundError: No module named 'app.domain'`
  - `ModuleNotFoundError: No module named 'app.config_loader'`

### 2.2 Implementation & Verification (GREEN Phase)
- **สร้างไฟล์ Source Code และ Prompt:**
  - `ai_persona_agent/app/domain.py`: นิยาม Enums และ Pydantic Models (Immutable/Frozen)
  - `ai_persona_agent/app/config_loader.py`: ฟังก์ชัน Normalization, SHA-256 Hashing, และ `load_prompt_bundle()`
  - `ai_persona_agent/prompts/shared_policy_v1.0.md`: นโยบายร่วมด้านความปลอดภัย, Evidence-first, ป้องกัน PII, และการส่งต่อผู้สอน
  - `ai_persona_agent/prompts/foundation_tutor_v1.0.md`: วงจรการสอน `Explain → Example → Check`
  - `ai_persona_agent/prompts/technician_v1.0.md`: วงจรการสอน `Observe → Check → Test → Verify`
  - `ai_persona_agent/prompts/troubleshooting_coach_v1.0.md`: วงจรการสอน `Hypothesis → Evidence → Question → Decision`
- **คำสั่งรัน:** `.venv/bin/pytest -v` (รันรวม 17 tests ในโครงการ)
- **ผลลัพธ์:** **ผ่านทั้งหมด 17 รายการใน 0.06 วินาที (GREEN)**

---

## 3. ลายพิมพ์ลายนิ้วมือการเข้ารหัส (Cryptographic Checksums)

ทุก Bundle ได้รับการตรวจสอบและสร้างค่า SHA-256 Checksum จากข้อความที่ผ่านการ Normalize เพื่อความโปร่งใสและตรวจสอบย้อนกลับได้:

| รายการ | SHA-256 Checksum |
|---|---|
| **Shared Policy v1.0** | `bbaefa7b585a8193358cafd343248b1c80db7259a80a4d1d61bdbf31bda93d7c` |
| **Foundation Tutor Persona v1.0** | `729d0e1186019949bf6423a0692244a3d3cc8f72886421e004ba6dd00a28dcd8` |
| **Foundation Tutor Combined Bundle** | `106eba0c0af63fe87c6868a3a00f3c910e7a40ff304b21a75b866370fd45e613` |
| **Technician Persona v1.0** | `a972365ef5e047ae303cfca77dbcfe39e56c85299cc85bb8c3520880982f3744` |
| **Technician Combined Bundle** | `b03990eff7dc6ff60d982a5d91a5d286fc106ba9195d24f99485e1469a76327a` |
| **Troubleshooting Coach Persona v1.0** | `45827dc2d7d0534fa9c9472f5c78dc1c79f068f9f266db31f4c316f3f75ec186` |
| **Troubleshooting Coach Combined Bundle** | `4ea8eb3a8023597efcedddd7f1e71c09042765fc8f5d54857386d857a31674ca` |

---

## 4. การตรวจสอบความปลอดภัย (Safety & Integrity Checks)
- **สแกน Secret Token:** ไม่พบคีย์จริง (`NO_OPENAI_API_KEYS_FOUND`)
- **การรักษาความสมบูรณ์ของไฟล์แม่บท:** `doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md` คงค่าแฮช `3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965` เหมือนเดิม 100%
