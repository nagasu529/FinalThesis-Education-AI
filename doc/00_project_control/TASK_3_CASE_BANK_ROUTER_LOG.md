# Task 3 Implementation Log: Case Bank, Evidence Tool and Deterministic Persona Router

**Project:** AI Persona Classroom Research  
**Task:** Task 3 — Case Bank, Evidence Tool and Deterministic Persona Router (Milestone 2)  
**Date:** 2026-10-25  
**Executor:** Implementation Subagent  
**Status:** Completed  

---

## 1. วัตถุประสงค์และขอบเขต (Objectives & Scope)

สร้างคลังกรณีจำลองการวินิจฉัยปัญหาฮาร์ดแวร์และเครือข่าย 3 เรื่อง (Case Bank v1.0), ระบบอ่านหลักฐานแบบ Read-only ที่จำกัดสิทธิ์ (Fail-closed Evidence Tool) และ Deterministic Persona Router ที่จัดสรรบทบาทการเรียนรู้ตามผลประเมิน Rubric 6 มิติ (0–3 คะแนน) โดยไม่พึ่งพา LLM

---

## 2. กรณีจำลองที่สร้าง (Simulation Cases v1.0)

1. **No Display / RAM Seating (`no_display_ram_v1.0.json`):**
   - อาการ: เครื่องเปิดติด พัดลมหมุน จอดำ No signal และมีเสียง Beep code 1 ยาว 2 สั้น
   - หลักฐานที่อนุญาต: `beep_code`, `monitor_check`, `motherboard_led`, `ram_physical_inspection`, `post_reseat_test`
   - ความปลอดภัย: ตัดไฟ ถอดปลั๊ก AC และคายประจุไฟฟ้าสถิตก่อนเปิดเคส
2. **APIPA / DHCP Issue (`dhcp_ip_v1.0.json`):**
   - อาการ: เชื่อมต่อสาย LAN มีไฟพอร์ต แต่ขึ้น Unidentified Network ได้รับหมายเลข 169.254.x.x
   - หลักฐานที่อนุญาต: `ipconfig_all`, `ping_gateway`, `dhcp_service_status`, `switch_port_inspection`, `post_cable_reconnect_test`
   - ความปลอดภัย: ตรวจสอบสายโดยไม่รีเซ็ตอุปกรณ์ส่วนกลางในห้องปฏิบัติการ
3. **DNS & Gateway Misconfiguration (`dns_gateway_v1.0.json`):**
   - อาการ: เข้าเว็บไม่ได้ ขึ้น DNS_PROBE_FINISHED_BAD_CONFIG แต่ ping 8.8.8.8 ผ่าน
   - หลักฐานที่อนุญาต: `ipconfig_display`, `ping_local_gateway`, `ping_public_ip`, `nslookup_test`, `post_dns_correction_test`
   - ความปลอดภัย: จดบันทึกค่าเดิมก่อนแก้ไขคอนฟิกเครือข่าย

---

## 3. กลไก Deterministic Persona Router

การจัดสรร Persona เป็นไปตามลำดับความสำคัญของมิติ Rubric ที่ล็อกไว้:
1. **Teacher Override:** หากผู้สอนกำหนด `teacher_override` พร้อมบันทึก `override_reason` ให้ใช้ตามนั้นทันที
2. **Foundational Deficit:** หากคะแนน `problem_identification < 2` หรือ `hypothesis_generation < 2` $\rightarrow$ กำหนด **Foundation Tutor**
3. **Procedural Deficit:** หากคะแนน `diagnostic_planning < 2` หรือ `verification < 2` $\rightarrow$ กำหนด **Technician**
4. **Evaluative Deficit / Mastery:** หากคะแนน `evidence_interpretation < 2` หรือ `decision_making < 2` หรือคะแนนผ่านทุกมิติ $\rightarrow$ กำหนด **Troubleshooting Coach**

---

## 4. ผลการทดสอบ (Test Evidence)
- **ไฟล์ทดสอบ:**
  - `ai_persona_agent/tests/test_case_bank.py` (5 tests)
  - `ai_persona_agent/tests/test_router.py` (6 tests)
- **ผลการรันชุดทดสอบทั้งหมด:** **28 passed in 0.12s** (รวม Task 1, Task 2 และ Task 3)
- **การรักษาความลับของ Root Cause:** ฟังก์ชัน `get_student_case_view()` ตัด `root_cause` ออกจาก payload ของนักศึกษา 100%
