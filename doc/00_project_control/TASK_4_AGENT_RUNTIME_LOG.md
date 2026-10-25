# Task 4 Implementation Log: Agent Runtime, Limited Tools and Safe Failure Behavior

**Project:** AI Persona Classroom Research  
**Task:** Task 4 — Agent Runtime, Limited Tools and Safe Failure Behavior (Milestone 2)  
**Date:** 2026-10-25  
**Executor:** Implementation Subagent  
**Status:** Completed  

---

## 1. วัตถุประสงค์และขอบเขต (Objectives & Scope)

สร้าง Agent Factory, Agent Runtime พร้อมกลไกเรียกเครื่องมือ (Tool Loop), ระบบ Guardrails ตรวจสอบ Input/Output (PII, Early Root Cause Revelation, Hardware Safety Warning) และมาตรการรองรับความผิดพลาดอย่างปลอดภัย (Graceful Fallback สำหรับ Timeout, 429 Rate Limit, Model 503) โดยทดสอบผ่าน **Fake Model Client Harness แบบ Offline 100% (ไม่เรียก Live API)**

---

## 2. องค์ประกอบที่สร้าง (Components Implemented)

1. **[app/settings.py](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/app/settings.py):** จัดการ Environment variables ผ่าน Pydantic Settings
2. **[app/guardrails.py](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/app/guardrails.py):**
   - ตรวจจับ PII (อีเมล, เบอร์โทร, รหัสนักศึกษา 8-13 หลัก)
   - ตรวจจับการเฉลยสาเหตุรากเหง้าก่อนผู้เรียนตั้งสมมติฐาน (Early root cause disclosure)
   - ตรวจจับคำแนะนำทางกายภาพที่ขาดคำเตือนตัดกระแสไฟฟ้า/ถอดปลั๊ก/คายประจุไฟฟ้าสถิต (Hardware safety check)
3. **[app/agent_factory.py](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/app/agent_factory.py):** สร้าง 3 Agent definitions จาก Model Contract เดียวกัน (`gpt-6.1-sol`, `medium`) พร้อมลงทะเบียนเครื่องมือ 2 ตัว: `request_case_evidence` และ `escalate_to_instructor`
4. **[app/agent_runtime.py](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/app/agent_runtime.py):**
   - รันวงจรคำขอและจัดส่งข้อมูล (Session loop)
   - เชื่อมต่อ Tool เรียกหลักฐานจาก CaseBank และส่งต่อผู้สอน
   - เปลี่ยนข้อความที่มองเห็นเป็น Safe Fallback เมื่อ Output ถูกบล็อก พร้อมแยกเก็บ Raw output ไว้ใน Incident log เพื่อการตรวจสอบวิจัย
5. **[tests/fakes/fake_model.py](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/tests/fakes/fake_model.py):** ชุดจำลองโมเดลออฟไลน์ (Fake Model Harness) รองรับ Tool Calling, Timeout, Rate Limit, และ Simulated Responses

---

## 3. ผลการทดสอบเชิงประจักษ์ (Test & Benchmark Results)
- **ไฟล์ทดสอบ:**
  - `ai_persona_agent/tests/test_agent_factory.py` (1 test)
  - `ai_persona_agent/tests/test_guardrails.py` (3 tests)
  - `ai_persona_agent/tests/test_agent_runtime.py` (5 tests)
- **ผลการรันชุดทดสอบทั้งโครงการ:** **37 passed in 0.05s** (ผ่าน 100% ทุกชุดทดสอบ)
- **การรับมือเหตุการณ์ผิดปกติ (Resilience):**
  - Timeout $\rightarrow$ แจ้งระบบตอบสนองช้า บันทึก `model_timeout` (ไม่มี Uncaught Exception)
  - 429 Rate Limit $\rightarrow$ แจ้งผู้ใช้งานหนาแน่น บันทึก `rate_limit_exceeded`
  - Input PII $\rightarrow$ ปิดกั้นข้อความ เตือนให้ใช้รหัสนามแฝง บันทึก `input_pii_detected`
  - Early Root Cause $\rightarrow$ แสดง Safe fallback ให้ผู้เรียนตั้งสมมติฐาน บันทึก `early_root_cause_disclosure`
