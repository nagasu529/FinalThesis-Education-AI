# ดัชนีเอกสารโครงการวิจัย (Documentation Index)

ยินดีต้อนรับสู่ศูนย์กลางเอกสารและแฟ้มข้อมูลโครงการวิจัย **AI Persona Classroom Research**  
เอกสารนี้ทำหน้าที่เป็นสารบัญหลักแสดงสถานะปัจจุบัน ลำดับชั้นอำนาจเอกสาร และประวัติการพัฒนาของแฟ้มข้อมูลทั้งหมดใน `doc/`

---

## 1. ลำดับชั้นอำนาจเอกสารปัจจุบัน (Current Authority Hierarchy)

| ลำดับอำนาจ | เอกสาร | ที่ตั้งแฟ้มข้อมูล | วัตถุประสงค์และขอบเขตอำนาจ |
|:---:|---|---|---|
| **สูงสุด** | คำสั่งตรงของผู้วิจัย | ดูบันทึกใน Change Notes | ข้อกำหนดหรือการเปลี่ยนแปลงล่าสุดที่ผู้วิจัยตัดสินใจโดยตรง |
| **1** | Locked Master Baseline v1.0 | [`doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md) | ระเบียบวิธีวิจัยแม่บท CAR 2 วงจร, APT, 3 Personas (Locked ห้ามแก้ไข) |
| **2** | Research Design Lock v1.3 | [`doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md) | รายละเอียดปฏิบัติการที่ล็อก: กรณีปัญหา 3 เรื่อง, กิจกรรม 5 ครั้ง, Rubric 18 คะแนน, แผนตรวจเครื่องมือ |
| **3** | รูปแบบและระเบียบรูปเล่ม | [`doc/05_sources/คู่มือสารนิพนธ์.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/คู่มือสารนิพนธ์.pdf) | รูปแบบการจัดหน้า ขนาดตัวอักษร บรรณานุกรม และสำนวนภาษาตามเกณฑ์บัณฑิตวิทยาลัย |
| **4** | ลำดับหัวข้อรายงาน 5 บท | [`doc/05_sources/รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/รายงานวิจัย%20บทที่%201-5%20ห้ามเผยแพร่%20ใช้ในการเรียนการ_261019_182621.pdf) | โครงสร้างลำดับการนำเสนอรายงานวิจัยในชั้นเรียน 5 บท *(เอกสารลับ ห้ามเผยแพร่)* |
| **5** | ข้อมูลรายวิชาและ CLO | [`doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx) | บริบทรายวิชา ED28203, ผลลัพธ์การเรียนรู้ CLO4, และโครงสร้างเนื้อหารายสัปดาห์ |
| **6** | ระบบ AI Agent | [`doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md)<br>[`doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md) | สถาปัตยกรรมระบบเว็บแอป AI Persona และแผนการพัฒนาระบบ |

---

## 2. แฟ้มข้อมูลปัจจุบันที่ใช้งาน (Current Working Files)

### 00_project_control (การควบคุมและติดตามสถานะ)
- [`00_STATUS_GAPS_AND_DECISIONS_v0.4.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md): สถานะโครงการล่าสุด ช่องว่างที่ต้องรอการยืนยันหน้างาน และการควบคุมความเสี่ยง
- [`REORGANIZATION_REPORT.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/REORGANIZATION_REPORT.md): รายงานสรุปการจัดระเบียบโครงสร้างเอกสาร การตรวจสอบค่าแฮช SHA-256 และการคงสภาพไฟล์
- [`TASK_1_BOOTSTRAP_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_1_BOOTSTRAP_LOG.md): บันทึกผลการสร้าง Safe Bootstrap, Local Version Control, และการล็อก Dependency
- [`TASK_2_DOMAIN_PROMPTS_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_2_DOMAIN_PROMPTS_LOG.md): บันทึกผลการสร้าง Domain Contracts, Versioned Prompts v1.0, และค่า Checksum ราย Persona
- [`TASK_3_CASE_BANK_ROUTER_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_3_CASE_BANK_ROUTER_LOG.md): บันทึกผลการสร้าง Case Bank 3 เรื่อง, Evidence Tool, และ Deterministic Router
- [`TASK_4_AGENT_RUNTIME_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_4_AGENT_RUNTIME_LOG.md): บันทึกผลการสร้าง Agent Runtime, Agent Factory, Guardrails, Offline Mock Loop และการทดสอบ 37 รายการ
- [`TASK_5_PERSISTENCE_AUDIT_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_5_PERSISTENCE_AUDIT_LOG.md): บันทึกผลการสร้าง Database Schema, Repositories, Audit Trail, Alembic Migrations และการทดสอบ 42 รายการ
- [`TASK_6_EVAL_BENCHMARK_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_6_EVAL_BENCHMARK_LOG.md): บันทึกผลการสร้าง Evaluation Harness 9 สถานการณ์, Automated Scorer, CLI Runner และผลการทดสอบ 48 รายการ
- [`TASK_7_CLASSROOM_WEB_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_7_CLASSROOM_WEB_LOG.md): บันทึกผลการสร้าง Classroom Web, Instructor Controls, Server-level AI Denial และ 20-Session Concurrency (55 รายการ)
- [`TASK_8_RESEARCH_EXPORT_LOG.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/00_project_control/TASK_8_RESEARCH_EXPORT_LOG.md): บันทึกผลการพัฒนาระบบส่งออกข้อมูลวิจัย 3 Profiles, Checksums SHA-256 และ Clean-Room Release Verifier (58 รายการ)

### 01_authority (ระเบียบวิธีวิจัยและเกณฑ์ที่ล็อกแล้ว)
- [`AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md): กรอบวิจัยแม่บทที่ล็อกไว้สมบูรณ์ (SHA-256: `3aea1edf...`)
- [`04_RESEARCH_DESIGN_LOCK_v1.3.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md): บันทึกการล็อกรายละเอียดปฏิบัติการรุ่นปัจจุบัน

### 02_chapters (ร่างบทวิจัยและเล่มรวมบทที่ 1–5)
- [`01_CHAPTER_1_DRAFT_v0.2.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md): ร่างบทที่ 1 ฉบับปรับปรุงพร้อมข้อมูล มคอ.3
- [`02_CHAPTER_2_DRAFT_v0.2.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md): ร่างบทที่ 2 วรรณกรรมที่เกี่ยวข้องและกรอบแนวคิดการวิจัย
- [`03_CHAPTER_3_DRAFT_v0.3.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md): ร่างบทที่ 3 วิธีดำเนินการวิจัย ผนวกสถาปัตยกรรมระบบ 5 ชั้น ผัง Router 3.1–3.3
- [`04_CHAPTER_4_DRAFT_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md): ร่างบทที่ 4 ผลการวิจัย (ผลการทดสอบระบบ AI 61 รายการ, Benchmark Gate B, Concurrency 20 ผู้เรียน และแม่แบบ CAR 6 มิติ)
- [`05_CHAPTER_5_DRAFT_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/05_CHAPTER_5_DRAFT_v0.1.md): ร่างบทที่ 5 สรุปผล อภิปรายผลตามทฤษฎี Scaffolding / Cognitive Apprenticeship และข้อเสนอแนะ
- [`AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_DRAFT_v0.1.docx`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_DRAFT_v0.1.docx): **เล่มรวมรายงานการวิจัยฉบับสมบูรณ์ 5 บท พร้อมภาพไดอะแกรมระบบและผลการทดสอบ (DOCX)**
- [`figures/`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/figures): ไดอะแกรมวิชาการความละเอียดสูง 5 แผนภาพ (ภาพที่ 1.1, 3.1, 3.2, 3.3, 4.1)
- [`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx): เล่มรวมร่างบทที่ 1–3 สำหรับตรวจทานและส่งมอบ (เดิม)
- [`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf): ตัวอย่างเล่มรวมบทที่ 1–3 ฉบับพรีวิวสำหรับตรวจการจัดรูปเล่ม (เดิม)

### 03_instruments (เครื่องมือวิจัยและแบบประเมินผู้ทรงคุณวุฒิ)
- [`05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md): พิมพ์เขียวเครื่องมือ, เกณฑ์ Rubric 6 มิติ 18 คะแนน, และแม่แบบคำนวณ
- [`06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/03_instruments/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md): ระเบียบวิธีการประเมิน 3 ด้าน 4 ขั้นตอนสำหรับผู้ทรงคุณวุฒิ 3 คน
- [`EXPERT_VALIDATION_PACKAGE_v0.1.docx`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/03_instruments/EXPERT_VALIDATION_PACKAGE_v0.1.docx): ชุดแบบประเมินผู้ทรงคุณวุฒิฉบับเต็มพร้อมพิมพ์
- [`EXPERT_VALIDATION_PACKAGE_PREVIEW_v0.1.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/03_instruments/EXPERT_VALIDATION_PACKAGE_PREVIEW_v0.1.pdf): เอกสารพรีวิวชุดส่งผู้ทรงคุณวุฒิ

### 04_agent_system (ระบบ AI Persona Agent)
- [`07_AI_AGENT_SYSTEM_DESIGN_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md): การออกแบบสถาปัตยกรรมระบบ, Agent contracts, และมาตรการความปลอดภัย
- [`08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md): แผนปฏิบัติการสร้างระบบทีละขั้นตอน (9 Tasks)
- [`09_AI_MODEL_BENCHMARK_AND_LOCK.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/09_AI_MODEL_BENCHMARK_AND_LOCK.md): รายงานผลการประเมิน 9 สถานการณ์และบันทึกการตัดสินใจเลือกรุ่นโมเดล (Gate B)
- [`10_AI_AGENT_TEST_DEPLOY_REPORT.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/10_AI_AGENT_TEST_DEPLOY_REPORT.md): รายงานผลการทดสอบระบบสมบูรณ์และคู่มือหลักฐานการวิจัยสำหรับการเขียนรายงาน
- [`CLASSROOM_RUNBOOK.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/doc/CLASSROOM_RUNBOOK.md): คู่มือการติดตั้งและปฏิบัติการในห้องเรียนคอมพิวเตอร์
- [`DATA_DICTIONARY.md`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/ai_persona_agent/doc/DATA_DICTIONARY.md): พจนานุกรมข้อมูลสำหรับการส่งออกผลการวิจัย (Research Data Export)

### 05_sources (แหล่งอ้างอิงและเอกสารต้นฉบับ)
- [`คู่มือสารนิพนธ์.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/คู่มือสารนิพนธ์.pdf): คู่มือบัณฑิตวิทยาลัย
- [`รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/รายงานวิจัย%20บทที่%201-5%20ห้ามเผยแพร่%20ใช้ในการเรียนการ_261019_182621.pdf): รายงานวิจัยตัวอย่าง *(ลับ)*
- [`มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx): มคอ.3
- [`AI_Persona_Classroom_Research_Presentation_Draft.docx`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/AI_Persona_Classroom_Research_Presentation_Draft.docx): ร่างนำเสนอแนวคิดวิจัย
- [`AI_Persona_Infographic_4pages_corrected.pdf`](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/AI_Persona_Infographic_4pages_corrected.pdf): อินโฟกราฟิกสรุปแนวคิด 4 หน้า

---

## 3. ประวัติเอกสารและฉบับก่อนหน้า (Superseded & Archive History)

เอกสารรุ่นก่อนหน้าที่ถูกแทนที่ ถูกย้ายไปจัดเก็บไว้ใน `doc/90_archive/` ตามหมวดหมู่ย่อย เพื่อรักษาประวัติการพัฒนาและคงความตรวจสอบย้อนกลับได้ครบถ้วน:

| หมวดใน Archive | แฟ้มข้อมูลที่ถูกแทนที่ | ถูกแทนที่โดย |
|---|---|---|
| `90_archive/00_project_control/` | `00_STATUS_GAPS_AND_DECISIONS.md`<br>`00_STATUS_GAPS_AND_DECISIONS_v0.2.md`<br>`00_STATUS_GAPS_AND_DECISIONS_v0.3.md` | `doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md` |
| `90_archive/01_authority/` | `04_RESEARCH_DESIGN_LOCK_v1.1.md`<br>`04_RESEARCH_DESIGN_LOCK_v1.2.md` | `doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md` |
| `90_archive/02_chapters/` | `01_CHAPTER_1_DRAFT_v0.1.md`<br>`02_CHAPTER_2_DRAFT_v0.1.md`<br>`02_CHAPTER_2_OUTLINE_AND_REVIEW_MATRIX_v0.1.md`<br>`03_CHAPTER_3_DEPENDENCY_CHECKLIST.md`<br>`03_CHAPTER_3_DRAFT_v0.1.md`<br>`03_CHAPTER_3_DRAFT_v0.2.md`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.1.docx`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.2.docx`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.1.pdf`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.2.pdf` | `01_CHAPTER_1_DRAFT_v0.2.md`<br>`02_CHAPTER_2_DRAFT_v0.2.md`<br>`02_CHAPTER_2_DRAFT_v0.2.md`<br>`03_CHAPTER_3_DRAFT_v0.3.md`<br>`03_CHAPTER_3_DRAFT_v0.3.md`<br>`03_CHAPTER_3_DRAFT_v0.3.md`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf` |
| `90_archive/03_instruments/` | `05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.1.md`<br>`05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.2.md` | `doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md` |

---

## 4. กฎการบำรุงรักษาเอกสาร

1. **ห้ามลบไฟล์ใด ๆ:** การจัดระเบียบต้องใช้วิธีคงชื่อเดิมและย้ายเข้าหมวดหมู่หรือคลังประวัติเท่านั้น
2. **รักษาความสมบูรณ์ของไบนารี:** ไฟล์ locked และ binary source ต้องมี SHA-256 ตรงกันทุกครั้ง
3. **การปรับปรุงรุ่น:** เมื่อออกร่างใหม่ ให้คงรุ่นเก่าไว้และบันทึกประวัติการเปลี่ยนแปลงใน Change Notes เสมอ
