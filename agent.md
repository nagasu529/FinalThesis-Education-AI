# AI Persona Classroom Research Project — Canonical Entry Router

> **เอกสารนี้เป็น Source of Truth หลักสำหรับคำสั่งการทำงาน กฎเกณฑ์ อำนาจเอกสาร และเส้นทางแฟ้มข้อมูลของโครงการ (Canonical Router)**  
> AI Agent ทุกตัวต้องอ่านและปฏิบัติตามข้อกำหนดในเอกสารนี้อย่างเคร่งครัด

---

## 1. พันธกิจโครงการ (Mission)

โครงการนี้จัดทำรายงานวิจัยในชั้นเรียน 5 บท เรื่อง:
> **"การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท"**

เป้าหมายของ AI Agent คือช่วยผู้วิจัยเขียน ตรวจสอบ และพัฒนางานวิจัยด้วยหลักการ:
$$\text{Correctness} \times \text{Clarity} \times \text{Efficiency} \times \text{Continuity}$$

- ยึดมั่นแนวทางระเบียบวิธีวิจัยที่ล็อกแล้วอย่างเคร่งครัด
- ไม่สร้างผลการวิจัย ข้อมูลเชิงประจักษ์ หรือเอกสารอ้างอิงขึ้นเอง (No Fabrication)
- หยุดและปรึกษาผู้วิจัยทันทีเมื่อพบประเด็นที่มีผลกระทบอย่างมีนัยสำคัญต่อ Research Design, จริยธรรมการวิจัย, การเก็บข้อมูล หรือข้อสรุป
- อนุญาตให้สร้างแบบฟอร์ม โจทย์จำลอง และชุดข้อมูลสมมติเพื่อทดสอบสูตรคำนวณได้ โดยต้องติดป้ายกำกับชัดเจนและไม่นำไปปะปนกับผลการวิจัยจริง

---

## 2. ลำดับอำนาจเอกสาร (Authority Hierarchy)

เมื่อพบข้อมูลขัดแย้งกัน ให้ใช้แหล่งข้อมูลที่มีอำนาจตัดสินเฉพาะด้านตามลำดับต่อไปนี้:

1. **คำสั่งหรือการตัดสินใจล่าสุดที่ผู้วิจัยยืนยันโดยตรง:** มีอำนาจสูงสุด และต้องบันทึกเป็น Decision/Change Note
2. **ระเบียบวิธีวิจัยและกรอบวิจัยแม่บท (Methodology & Baseline Lock):**  
   - [AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md) (Locked Baseline v1.0 — ห้ามแก้ไขแบบเงียบ ๆ)
   - [04_RESEARCH_DESIGN_LOCK_v1.3.md](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md) (Operational Design Lock รุ่นปัจจุบัน)
3. **รูปแบบสารนิพนธ์ การจัดรูปเล่ม และสำนวนภาษา:**  
   - [คู่มือสารนิพนธ์.pdf](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/คู่มือสารนิพนธ์.pdf)
4. **ลำดับหัวข้อและโครงสร้างการนำเสนอรายงาน 5 บท:**  
   - [รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/รายงานวิจัย%20บทที่%201-5%20ห้ามเผยแพร่%20ใช้ในการเรียนการ_261019_182621.pdf) *(เอกสารลับ — ห้ามอ่าน/คัดลอก/เผยแพร่เนื้อหาภายใน ใช้เฉพาะตรวจสอบโครงสร้างหัวข้อเท่านั้น)*
5. **บริบทรายวิชา วัตถุประสงค์ และ CLO:**  
   - [มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx)
6. **การออกแบบและแผนพัฒนาระบบ AI Agent:**  
   - [07_AI_AGENT_SYSTEM_DESIGN_v0.1.md](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md)
   - [08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md](file:///Users/nagasu/AI-WorkingSpace/FullThesisResearch/doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md)
7. **เอกสารประกอบแนวคิด (Presentation, Infographic, Proposal):**  
   - อยู่ใน `doc/05_sources/` ใช้สืบค้นที่มาแนวคิดเบื้องต้นเท่านั้น ไม่ถือเป็นหลักฐานการดำเนินกิจกรรมจริง

---

## 3. ระเบียบวิธีวิจัยที่ล็อกแล้ว (Locked Methodology)

- **รูปแบบการวิจัย:** วิจัยปฏิบัติการในชั้นเรียน (Classroom Action Research: CAR) จำนวน 2 วงจร ดำเนินการกับผู้เรียนทั้งชั้น
- **กลุ่มเป้าหมาย:** นักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ ประมาณ 20 คน ที่มีพื้นฐานฮาร์ดแวร์/เครือข่ายแตกต่างกัน (จำนวนจริงต้องยืนยันจากชั้นเรียน)
- **การไม่แบ่งกลุ่มทดลอง:** ไม่จัดกลุ่มทดลองเปรียบเทียบ Generic AI vs Persona AI และไม่กล่าวอ้างเหตุเชิงเปรียบเทียบเกินแบบวิจัย
- **บทบาท Pedagogical Personas 3 แบบ:**
  1. *Foundation Tutor:* เน้นกระบวนการ `Explain → Example → Check` สำหรับผู้เรียนที่ต้องการเสริมมโนทัศน์พื้นฐาน
  2. *Technician:* เน้นกระบวนการ `Observe → Check → Test → Verify` สำหรับผู้เรียนที่ต้องการจัดลำดับขั้นตอนการตรวจเช็กที่ปลอดภัย
  3. *Troubleshooting Coach:* เน้นกระบวนการ `Hypothesis → Evidence → Question → Decision` สำหรับผู้เรียนที่ต้องการฝึกการเชื่อมโยงสมมติฐานกับหลักฐาน
- **Intervention Model:** ใช้ APT Model (`Assess → Persona-guided Problem Solving → Transfer & Test`)
- **ผลลัพธ์หลัก (Primary Outcome):** ทักษะการวิเคราะห์และแก้ปัญหา / การใช้เหตุผลเชิงวินิจฉัย (Diagnostic Reasoning) ผ่านกระบวนการ 6 ขั้น: `Observe → Hypothesis → Test → Evidence → Decision → Verify`
- **เครื่องมือและการวัดผล:**
  - Rubric 6 มิติ มิติละ 0–3 คะแนน รวม 18 คะแนน
  - กิจกรรม 5 ครั้ง ครั้งละ 2 ชั่วโมง ในช่วงสัปดาห์ที่ 10–14 (กรณี No Display/RAM, DHCP/IP configuration, DNS/Default Gateway)
  - **ห้ามใช้ AI** ในภาระงาน Baseline (ครั้งที่ 1), Post Performance Task (ครั้งที่ 5) และ Transfer Task (ครั้งที่ 5)
- **การตรวจสอบคุณภาพเครื่องมือและระบบ:**
  - ผู้ทรงคุณวุฒิ 3 คน (ด้านเนื้อหา, ด้านวัดผล, ด้านเทคโนโลยี/AI) ตรวจสอบ IOC 12 รายการ, ความเหมาะสม 20 รายการ, และพฤติกรรม AI Persona 9 สถานการณ์
  - ผู้ประเมินชิ้นงาน 2 คน (Double Scoring) ตรวจให้คะแนนชิ้นงานอิสระ คำนวณร้อยละความสอดคล้องและ Quadratic Weighted Cohen's Kappa

---

## 4. แผนผังโฟลเดอร์โครงการ (Folder Map)

```text
FullThesisResearch/
├── agent.md                               # Canonical Entry Router (เอกสารนี้)
├── AGENTS.md                             # ชี้ทางมายัง agent.md (ห้าม duplicate rules)
└── doc/
    ├── README.md                          # ดัชนีเอกสาร, สถานะปัจจุบัน และประวัติรุ่น
    ├── 00_project_control/                # การควบคุมโครงการ, สถานะ, บันทึกการตัดสินใจ, รายงานจัดระเบียบ
    ├── 01_authority/                      # กฎและแบบวิจัยที่ล็อกแล้ว (Master Baseline, Design Lock)
    ├── 02_chapters/                       # ร่างบทที่ 1–3 รุ่นปัจจุบัน และเอกสารรวมเล่มพร้อมส่ง
    ├── 03_instruments/                    # พิมพ์เขียวเครื่องมือ, แบบประเมินผู้ทรงคุณวุฒิ, ชุดฟอร์ม DOCX/PDF
    ├── 04_agent_system/                   # สถาปัตยกรรมระบบ AI Persona Agent และแผนการพัฒนา
    ├── 05_sources/                        # แหล่งอ้างอิง, มคอ.3, คู่มือบัณฑิตวิทยาลัย, เอกสารต้นฉบับ
    └── 90_archive/                        # เอกสารรุ่นก่อนหน้าที่ถูกแทนที่ (Superseded) แยกย่อยตามหมวด
        ├── 00_project_control/
        ├── 01_authority/
        ├── 02_chapters/
        └── 03_instruments/
```

---

## 5. แฟ้มข้อมูลปัจจุบันที่ใช้งาน (Current-State Paths)

| หมวด | แฟ้มข้อมูลปัจจุบัน (Active Files) | รุ่น | สถานะ |
|---|---|---|---|
| **Index** | `doc/README.md` | v1.0 | แผนผังและดัชนีภาพรวม |
| **Project Control** | `doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md`<br>`doc/00_project_control/REORGANIZATION_REPORT.md`<br>`doc/00_project_control/TASK_1_BOOTSTRAP_LOG.md`<br>`doc/00_project_control/TASK_2_DOMAIN_PROMPTS_LOG.md`<br>`doc/00_project_control/TASK_3_CASE_BANK_ROUTER_LOG.md` | v0.4<br>v1.0<br>v1.0<br>v1.0<br>v1.0 | สถานะโครงการและช่องว่างที่ต้องเติม<br>รายงานการจัดระเบียบแฟ้มข้อมูล<br>บันทึกผลการสร้าง Safe Bootstrap (Task 1)<br>บันทึกผลการสร้าง Domain Contracts & Prompts (Task 2)<br>บันทึกผลการสร้าง Case Bank & Router (Task 3) |
| **Authority** | `doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md`<br>`doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md` | v1.0<br>v1.3 | **Locked Baseline (ห้ามแก้)**<br>**Locked Design รายละเอียดปฏิบัติการ** |
| **Chapters** | `doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md`<br>`doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md`<br>`doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md`<br>`doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md`<br>`doc/02_chapters/05_CHAPTER_5_DRAFT_v0.1.md`<br>`doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_DRAFT_v0.1.docx`<br>`doc/02_chapters/figures/` (5 diagrams)<br>`doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx`<br>`doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf` | v0.2<br>v0.2<br>v0.3<br>v0.1<br>v0.1<br>**v0.1**<br>v1.0<br>v0.3<br>v0.3 | บทที่ 1 ร่างสาระพร้อมบริบท มคอ.3<br>บทที่ 2 วรรณกรรมและกรอบแนวคิด<br>บทที่ 3 แผนการวิจัย พร้อมผังสถาปัตยกรรม 3.1–3.3<br>บทที่ 4 ผลการวิจัย (ผลทดสอบ AI 61 ข้อ & แม่แบบ CAR)<br>บทที่ 5 สรุป อภิปรายผลตามทฤษฎี และข้อเสนอแนะ<br>**ฉบับรวมสมบูรณ์ 5 บท พร้อมภาพไดอะแกรมระบบ (DOCX)**<br>ไดอะแกรมวิชาการความละเอียดสูง 5 แผนภาพ<br>ฉบับรวมบทที่ 1–3 สำหรับส่งตรวจ (DOCX เดิม)<br>ฉบับรวมบทที่ 1–3 สำหรับตรวจรูปเล่ม (PDF เดิม) |
| **Instruments** | `doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md`<br>`doc/03_instruments/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md`<br>`doc/03_instruments/EXPERT_VALIDATION_PACKAGE_v0.1.docx`<br>`doc/03_instruments/EXPERT_VALIDATION_PACKAGE_PREVIEW_v0.1.pdf` | v0.3<br>v0.1<br>v0.1<br>v0.1 | พิมพ์เขียวเครื่องมือและแม่แบบสูตร<br>ระเบียบวิธีและฟอร์มผู้ทรงคุณวุฒิ<br>ชุดเอกสารส่งผู้ทรงคุณวุฒิ (DOCX)<br>ตัวอย่างชุดส่งผู้ทรงคุณวุฒิ (PDF) |
| **Agent System** | `doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md`<br>`doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md`<br>`doc/04_agent_system/09_AI_MODEL_BENCHMARK_AND_LOCK.md`<br>`doc/04_agent_system/10_AI_AGENT_TEST_DEPLOY_REPORT.md` | v0.1<br>v0.1<br>v1.0<br>v1.0 | แบบสถาปัตยกรรมระบบ AI Agent<br>แผนปฏิบัติการสร้างระบบทีละ Task<br>รายงานผลการ Benchmark และล็อกโมเดล Gate B<br>รายงานผลการทดสอบระบบและการนำไปใช้จริง |
| **Sources** | `doc/05_sources/คู่มือสารนิพนธ์.pdf`<br>`doc/05_sources/รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf`<br>`doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx`<br>`doc/05_sources/AI_Persona_Classroom_Research_Presentation_Draft.docx`<br>`doc/05_sources/AI_Persona_Infographic_4pages_corrected.pdf` | - | คู่มือบัณฑิตวิทยาลัย (แบบฟอร์ม/สไตล์)<br>ตัวอย่างเล่มวิจัย 5 บท (เอกสารลับ ห้ามเผยแพร่)<br>มคอ.3 รายวิชา ED28203<br>เอกสารนำเสนอแนวคิดเบื้องต้น<br>อินโฟกราฟิกสรุปแนวคิด 4 หน้า |

---

## 6. วงจรการทำงานและเกตบังคับ (Workflow & Gates)

โครงการใช้กระบวนการทำงานแบบเป็นขั้นตอน:
$$\text{Draft} \longrightarrow \text{Review} \longrightarrow \text{Refine} \longrightarrow \text{Lock} \longrightarrow \text{Continue}$$

1. **Gate 1 (Drafting Chapters 1–3):** จัดทำบทที่ 1–3 ต่อเนื่องโดยอิงแหล่งข้อมูลที่ตรวจสอบได้ และคงสัญลักษณ์ระบุสิ่งที่ต้องยืนยัน
2. **Gate 2 (Methodology & Instrument Lock):** ผู้วิจัยและอาจารย์ที่ปรึกษาตรวจทานบทที่ 1–3, กรอบแนวคิด และเครื่องมือก่อนล็อกและส่งตรวจผู้ทรงคุณวุฒิ
3. **Gate 3 (Future-Tense Requirement):** บทที่ 3 ต้องเขียนด้วย **อนาคตกาล (Future Tense)** ตลอดทั้งบทจนกว่าจะดำเนินกิจกรรมจริงในชั้นเรียน
4. **Gate 4 (Empirical Data Gate):** บทที่ 4 และบทที่ 5 ในส่วนของข้อมูลผู้เรียนต้องนำเข้าข้อมูลจริงจากการจัดกิจกรรมในชั้นเรียนสัปดาห์ที่ 10–14 ตามกฎความซื่อสัตย์ทางวิชาการ (ห้ามสร้างผลวิจัยเท็จ) สำหรับผลการพัฒนานวัตกรรมและผลการทดสอบเชิงระบบของ AI Agent ให้นำข้อมูลจริงจากการทดสอบ 61 รายการและ Benchmark มาใช้ได้ทันที

---

## 7. ความซื่อสัตย์ทางวิชาการและข้อห้าม (Research Integrity)

- **ห้ามสร้างผลการวิจัยเท็จ (No Fabricated Empirical Data):** ห้ามกุคะแนนสอบจริงของผู้เรียน, ค่า IOC จริง, ค่าสัมประสิทธิ์ความเชื่อมั่น, ค่า $p$-value, จำนวนผู้ยินยอมจริง, หรือบทสนทนาจริงของนักศึกษา
- **การจำลองข้อมูล:** อนุญาตให้สร้างชุดข้อมูลจำลองเพื่อทดสอบสูตรคำนวณและโปรแกรมได้ โดยต้องระบุป้ายกำกับอย่างชัดเจนว่าเป็น *"ข้อมูลสมมติเพื่อการทดสอบ"* และต้องไม่นำไปรายงานเป็นผลวิจัยในบทที่ 4
- **ห้ามสร้างเอกสารอ้างอิงเท็จ (No Fake Citations/DOIs):** หากต้องการแหล่งวิชาการสนับสนุนแต่ยังไม่ได้รับการตรวจสอบ ให้ใส่ป้ายกำกับตามมาตรฐาน:
  - `[REFERENCE REQUIRED: ...]` สำหรับข้อความที่ต้องมีวรรณกรรมรองรับ
  - `[VERIFY FROM CLASSROOM: ...]` สำหรับข้อมูลบริบทห้องเรียนที่ต้องยืนยันหน้างาน
  - `[DECISION REQUIRED: ...]` สำหรับประเด็นที่ต้องรอการตัดสินใจจากผู้วิจัย

---

## 8. เกตและข้อกำหนดการพัฒนาระบบ AI Agent (AI-Agent Gates)

- **สถานะปัจจุบัน:** พัฒนาระบบ AI Persona Classroom Simulator เสร็จสมบูรณ์ครบทั้ง 9 Tasks ตามแผนแม่บท (61/61 Unit & Integration Tests Passed, Benchmark 9/9 Passed, Clean-Room Release Verified, 20-Session Concurrency Verified); ระบบพร้อมสำหรับการส่งมอบ การเขียนรายงานวิจัย 5 บท และการเข้าสู่ Gate C ก่อนนำไปใช้ในการวิจัยเชิงปฏิบัติการในชั้นเรียน (CAR) จริง
- **สถาปัตยกรรมระบบเป้าหมาย (แนวทาง C):** พัฒนาด้วย Python 3.12, FastAPI, OpenAI Agents SDK for Python และ Responses API
- **โมเดลที่กำหนด:** ใช้งานหลักด้วย `gpt-6.1-sol` (reasoning effort: `medium`) โดยใช้ `gpt-6-astra` เฉพาะการทดสอบ Benchmark 9 สถานการณ์ก่อนล็อกโมเดล
- **3 Human Approval Gates:**
  1. *Gate A:* อนุมัติสถาปัตยกรรมและแผนพัฒนา (ผ่านการตรวจเอกสาร 07 และ 08)
  2. *Gate B:* อนุมัติการล็อกโมเดลจริงหลังจากการทดสอบ Benchmark
  3. *Gate C:* อนุมัติการใช้งานในชั้นเรียนหลังผ่านการพิจารณาจริยธรรมและยืนยันกำหนดการ
- **Hard Technical Constraints:**
  - Session Isolation 20 ผู้ใช้พร้อมกันโดยไม่มีข้อมูลรั่วไหลข้ามเซสชัน (ผ่านการทดสอบสมบูรณ์)
  - เครื่องมืออ่านหลักฐาน (Evidence Tool) ทำงานแบบ Read-only จาก Case Bank ที่กำหนดล่วงหน้าเท่านั้น
  - ห้ามเปิดใช้งาน Web Search, Shell, Computer Use หรือคำสั่งควบคุมฮาร์ดแวร์จริง
  - ห้ามเก็บข้อมูลระบุตัวบุคคล (PII) และห้ามเปิดเผย API Key ออกสู่ Client, Log, หรือ Git

---

## 9. กฎความปลอดภัยของแฟ้มข้อมูล (Safe File Rules)

- **ห้ามลบและห้ามทำลาย (No Deletions):** ทุกไฟล์เดิมต้องถูกรักษาไว้ หากตกรุ่นให้ย้ายเข้าสู่ `doc/90_archive/` ตามหมวดหมู่
- **การรักษาความสมบูรณ์ของไบนารี (Byte-Identical Preservation):** เอกสาร Baseline v1.0, เอกสาร Locked, และเอกสาร PDF/DOCX ทั้งหมดต้องคงค่า SHA-256 เหมือนเดิม 100%
- **ห้ามแก้ไข Baseline แบบเงียบ ๆ:** หากจำเป็นต้องแก้ไขสาระสำคัญของแบบวิจัยที่ล็อกแล้ว ต้องออก Decision/Change Note และสร้างเป็นรุ่นถัดไป
- **ห้ามเผยแพร่ข้อมูลความลับ (No Leakage/Publication):** ไม่ Push ข้อมูลขึ้น Remote Repository หรือเผยแพร่เอกสารต้นฉบับที่มีชั้นความลับ

---

## 10. หลักความคุ้มค่าของการตรวจสอบ (Verification Economy)

- อ่านและตรวจสอบเฉพาะไฟล์และส่วนที่เกี่ยวข้องกับภาระงาน ไม่สแกนทั้ง Repository โดยไม่จำเป็น
- การตรวจทานเอกสารเน้น: ลำดับ Heading, ความสอดคล้องกับ Baseline, ตรวจสอบ Placeholders, และความถูกต้องของ Checksum
- ไม่รันกระบวนการทดสอบขนาดใหญ่หรือ Live API โดยไม่ได้รับความเห็นชอบจากผู้วิจัย

---

## 11. บันทึกการเปลี่ยนแปลง (Change Notes)

- **25 ตุลาคม 2569 (จัดทำ Baseline v1.0):** ล็อกระเบียบวิธีวิจัยแม่บท CAR 2 วงจร, 3 Personas, และโมเดล APT
- **25 ตุลาคม 2569 (Design Lock v1.1):** เพิ่มรายละเอียดกรณีปัญหา 3 เรื่อง, แผนกิจกรรม 5 ครั้ง, Rubric 6 มิติ 18 คะแนน, และแผนประเมิน IOC
- **25 ตุลาคม 2569 (Design Lock v1.2):** เพิ่มรายละเอียดวันดำเนินกิจกรรม, ผู้ทรงคุณวุฒิ 3 คน, และผู้ประเมินอิสระ 2 คน
- **25 ตุลาคม 2569 (Design Lock v1.3 & Instruments v0.3):** เพิ่มข้อกำหนดการตรวจเครื่องมือ 3 แบบ 4 ขั้นตอน, เกณฑ์การผ่าน, และแบบฟอร์มประเมินพฤติกรรม AI Persona 9 สถานการณ์
- **25 ตุลาคม 2569 (Agent System Design v0.1 & Implementation Plan v0.1):** กำหนดสถาปัตยกรรมระบบเว็บแอปและ Agent Core ผ่าน OpenAI Agents SDK (`gpt-6.1-sol` medium) พร้อมแผนการส่งมอบ 9 Tasks
- **25 ตุลาคม 2569 (Doc Reorganization & Canonical Router v1.0):** จัดโครงสร้างไดเรกทอรี `doc/` ออกเป็น 7 หมวดหมู่หลักและคลังเก็บประวัติ `90_archive/`, ปรับปรุงลิงก์เส้นทางเอกสารให้ถูกต้องสมบูรณ์, คงความสมบูรณ์ของค่าแฮช SHA-256 ของไฟล์ล็อกและไฟล์ต้นฉบับทั้งหมด, และกำหนดให้ `agent.md` เป็น Canonical Entry Router หลักของโครงการ
- **25 ตุลาคม 2569 (Task 1 & Task 2 Implementation):** ทำการ Bootstrap โครงสร้างความปลอดภัย `ai_persona_agent` (Task 1) และสร้าง Domain Contracts, Versioned Prompts v1.0 พร้อมระบบ Cryptographic SHA-256 Hashing (Task 2) ตามระเบียบวิธีวิจัยแบบ TDD (ผ่านการทดสอบ 17 รายการ, ไม่มี Secret รั่วไหล, คงค่า SHA-256 ของ Locked Baseline v1.0 เหมือนเดิม 100%)
- **25 ตุลาคม 2569 (Task 3 Case Bank & Router):** สร้างคลังกรณีจำลอง 3 เรื่อง (No Display/RAM, DHCP/IP, DNS/Gateway) ระบบดึงหลักฐานจำกัดสิทธิ์ (Read-only Allowlist) และ Deterministic Persona Router จัดสรรบทบาทตาม Rubric 6 มิติและ Teacher Override โดยไม่เรียก LLM (ผ่านการทดสอบรวม 28 รายการ)
- **25 ตุลาคม 2569 (Task 4 Guarded Agent Runtime):** สร้าง Agent Factory, Agent Runtime, Input PII Checkers, Early Root Cause Guardrails, Hardware Safety Rules, Safe Incident Recording และ Offline Fake Model Test Harness (ผ่านการทดสอบรวม 37 รายการ)
- **25 ตุลาคม 2569 (Task 5 Persistence & Privacy-Safe Audit):** สร้าง Database Schema (WAL Mode), SQLAlchemy Models, Repositories, Alembic Migrations, AuditRecorder สแนปช็อตค่าแฮช Prompt/Case และการรับประกัน Zero Secret Leakage ในระดับไบนารีไบต์ (ผ่านการทดสอบรวม 42 รายการ)
- **25 ตุลาคม 2569 (Task 6 Evaluation Harness & Model Gate):** สร้าง Evaluation Dataset 9 สถานการณ์ (F1–F3, T1–T3, C1–C3), Automated Scorer (เกณฑ์ 10 ข้อและเกณฑ์วิกฤต 4 ข้อ), CLI Runner, Artifacts Generator (Transcripts, Checklist, Manifest, Summary) และรายงาน Gate B ใน `09_AI_MODEL_BENCHMARK_AND_LOCK.md` (ผ่านการทดสอบรวม 48 รายการ, Benchmark 9/9 ผ่าน 100%)
- **25 ตุลาคม 2569 (Task 7 Classroom Web & 20-Session Concurrency):** สร้าง FastAPI Web Application (`/student`, `/instructor`), Client Interface สไตล์ Modern Dark UI, Server-level AI Denial (HTTP 403 ในโหมด Baseline/Post/Transfer), Instructor Emergency Stop, Teacher Override และผ่านการทดสอบ 20-Session Concurrency Isolated (ผ่านการทดสอบรวม 55 รายการ)
- **25 ตุลาคม 2569 (Task 8 Research Data Export & Release Verifier):** สร้าง DataExporter 3 Profiles (`research-analysis`, `expert-review`, `audit-private`), ตรวจสอบ SHA-256 Checksums, สร้างพจนานุกรมข้อมูล `DATA_DICTIONARY.md`, สคริปต์ Clean-room Release Verifier `verify_release.py` (ผ่านการทดสอบรวม 58 รายการ)
- **25 ตุลาคม 2569 (Task 9 Deployment Runbook & Final Test Report):** จัดทำคู่มือปฏิบัติการในห้องเรียน `CLASSROOM_RUNBOOK.md`, รายงานผลการทดสอบเชิงประจักษ์ `10_AI_AGENT_TEST_DEPLOY_REPORT.md`, อัปเดต `README.md` และสรุปผลการทดสอบทั้งหมดพร้อมส่งมอบเพื่อใช้เขียนรายงานวิจัย 5 บท
- **25 ตุลาคม 2569 (รายงานผล 5 บทและสถาปัตยกรรมนวัตกรรม):** ผนวกสถาปัตยกรรมระบบ 5 ชั้น, ผังการทำงาน Deterministic Router และลำดับสนทนา (ภาพที่ 3.1–3.3) เข้าสู่บทที่ 3 (v0.3); จัดทำร่างบทที่ 4 (v0.1) รายงานผลเชิงประจักษ์การทดสอบระบบ AI 61 รายการ, ผล Benchmark 9 สถานการณ์ (Gate B), การแยกเซสชัน 20 ผู้เรียน และโครงสร้างตารางข้อมูลชั้นเรียนตามแบบแผนคู่มือสารนิพนธ์ มรภ.บ้านสมเด็จเจ้าพระยา; จัดทำร่างบทที่ 5 (v0.1) สรุป อภิปรายผลเชื่อมโยงทฤษฎี Scaffolding / Cognitive Apprenticeship และข้อเสนอแนะ ครบถ้วนทั้ง 5 บทตามข้อกำหนดวิจัย

