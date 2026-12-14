# AI Persona Classroom Research Project — Canonical Entry Router

> **เอกสารนี้เป็น Source of Truth หลักสำหรับคำสั่งการทำงาน กฎเกณฑ์ อำนาจเอกสาร และเส้นทางแฟ้มข้อมูลของโครงการ (Canonical Router)**  
> AI Agent ทุกตัวต้องอ่านและปฏิบัติตามข้อกำหนดในเอกสารนี้อย่างเคร่งครัด

---

## 1. พันธกิจโครงการ (Mission)

โครงการนี้จัดทำรายงานวิจัยในชั้นเรียน 5 บท และบทความวิจัย เรื่อง:
> **ชื่อเรื่องเล่มการศึกษารายกรณี 5 บท:** "การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท" *(ประเภทเอกสาร: การศึกษารายกรณี / Case Study)*  
> **ชื่อเรื่องบทความวิจัย (Submitted):** "การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท สำหรับนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา" (*Development of Computer Hardware and Network Troubleshooting Skills Using Role-Specified Pedagogical Artificial Intelligence Agents for Second-Year Computer Education Students*)  
> **ผู้วิจัย:** ดร.กิตติ เชี่ยวชาญ (Dr. Kitti Chiewchan) | **อาจารย์ที่ปรึกษาหลัก:** ผู้ช่วยศาสตราจารย์ ดร.ธนภัทร จันทร์เจริญ (Assistant Professor Dr. Tanaput Chancharoen) | **คณบดีบัณฑิตวิทยาลัย:** ผศ.ดร.นุกูล สาระวงศ์  
> **สถานะล่าสุด (7 ธันวาคม 2569):** บทความวิจัย 10 หน้า (`latex/research_article_10pages.tex`) **Submitted เรียบร้อยแล้ว** และเล่มการศึกษารายกรณี 5 บท **แก้ไขครบทั้งเล่มตามข้อเสนอแนะอาจารย์ที่ปรึกษารอบแรก 16 ประเด็น (Second Release: `latex/bsru_thesis_template.pdf`, 89 หน้า, 0 errors/warnings)** ดูสรุปการส่งต่อได้ที่ [CURRENT_HANDOFF.md](./CURRENT_HANDOFF.md)

เป้าหมายของ AI Agent คือช่วยผู้วิจัยเขียน ตรวจสอบ แก้ไข ปิดเล่ม และพัฒนางานวิจัยด้วยหลักการ:
$$\text{Correctness} \times \text{Clarity} \times \text{Efficiency} \times \text{Continuity}$$

- ยึดมั่นแนวทางระเบียบวิธีวิจัยที่ล็อกแล้วอย่างเคร่งครัด
- ไม่สร้างผลการวิจัย ข้อมูลเชิงประจักษ์ หรือเอกสารอ้างอิงขึ้นเอง (No Fabrication)
- หยุดและปรึกษาผู้วิจัยทันทีเมื่อพบประเด็นที่มีผลกระทบอย่างมีนัยสำคัญต่อ Research Design, จริยธรรมการวิจัย, การเก็บข้อมูล หรือข้อสรุป
- อนุญาตให้สร้างแบบฟอร์ม โจทย์จำลอง และชุดข้อมูลสมมติเพื่อทดสอบสูตรคำนวณหรือสาธิตโครงสร้างรายงาน (Demonstration Sample Run) ได้ โดยต้องติดป้ายกำกับชัดเจนและพร้อมแทนที่ด้วยข้อมูลจริงเมื่อดำเนินการเก็บข้อมูลเสร็จสิ้น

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

- **วัตถุประสงค์ของการวิจัย (3 ข้อหลักที่ปรับปรุงตามข้อเสนอแนะอาจารย์ที่ปรึกษา):**
  1. เพื่อพัฒนาตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย สำหรับนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา
  2. เพื่อตรวจสอบคุณภาพเครื่องมือวิจัย และวิเคราะห์บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท ให้สอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้
  3. เพื่อศึกษาพัฒนาการทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา ที่เรียนรู้ด้วยตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่
- **รูปแบบการวิจัย:**
  - *ในเล่มรายงานวิจัย 5 บท:* วิจัยปฏิบัติการในชั้นเรียน (Classroom Action Research: CAR) จำนวน 2 วงจร ดำเนินการกับผู้เรียนทั้งชั้น
  - *ในบทความวิจัย (Research Article):* นำเสนอในกรอบการวิจัยเชิงทดลอง (Experimental Research) แบบกลุ่มเดียววัดผลก่อนและหลังการทดลอง (One-Group Pretest-Posttest Design) ร่วมกับการเก็บข้อมูลตามวงรอบการทดลอง 2 วงจร (ตามข้อเสนอแนะของอาจารย์ที่ปรึกษาสำหรับการตีพิมพ์วารสาร)
- **กลุ่มเป้าหมาย:** นักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา คณะครุศาสตร์ มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา จำนวน 20 คน (เลือกแบบเจาะจง Purposive Sampling จากผู้ลงทะเบียนเรียนรายวิชา ED 28203)
- **กรอบแนวคิดการวิจัย (ภาพที่ 1.1 แบบ 2 กล่องความสัมพันธ์):**
  - *ตัวแปรต้น (Independent Variable):* นวัตกรรมตัวช่วยการเรียนรู้ AI 3 บทบาท (Foundation Tutor, Technician, Troubleshooting Coach) ควบคุมด้วยสถาปัตยกรรมความปลอดภัย 5 ชั้น และ Deterministic Router ภายใต้รูปแบบการจัดการเรียนรู้ APT Model ร่วมกับแบบประเมินทักษะการแก้ปัญหา 6 มิติ (18 คะแนน) ที่ใช้มอนิเตอร์ผู้เรียน
  - *ตัวแปรตาม (Dependent Variable):* ทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย (Diagnostic Reasoning 6 ขั้นตอน) และความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่ (Transfer of Learning)
- **การไม่แบ่งกลุ่มทดลอง:** ไม่จัดกลุ่มทดลองเปรียบเทียบ Generic AI vs Persona AI และไม่กล่าวอ้างเหตุเชิงเปรียบเทียบเกินแบบวิจัย
- **บทบาท Pedagogical Personas 3 แบบ:**
  1. *Foundation Tutor:* เน้นกระบวนการ `Explain → Example → Check` สำหรับผู้เรียนที่ต้องการเสริมมโนทัศน์พื้นฐาน
  2. *Technician:* เน้นกระบวนการ `Observe → Check → Test → Verify` สำหรับผู้เรียนที่ต้องการจัดลำดับขั้นตอนการตรวจเช็กที่ปลอดภัย
  3. *Troubleshooting Coach:* เน้นกระบวนการ `Hypothesis → Evidence → Question → Decision` สำหรับผู้เรียนที่ต้องการฝึกการเชื่อมโยงสมมติฐานกับหลักฐาน
- **Intervention Model:** ใช้ APT Model (`Assess → Persona-guided Problem Solving → Transfer & Test`)
- **ผลลัพธ์หลัก (Primary Outcome):** ทักษะการวิเคราะห์และแก้ปัญหา / การใช้เหตุผลเชิงวินิจฉัย (Diagnostic Reasoning) ผ่านกระบวนการ 6 ขั้น: `Observe → Hypothesis → Test → Evidence → Decision → Verify`
- **เครื่องมือและการวัดผล:**
  - Rubric 6 มิติ มิติละ 0–3 คะแนน รวม 18 คะแนน (ใช้เป็นทั้งเครื่องมือวัดผลและมอนิเตอร์พัฒนาการผู้เรียน)
  - กิจกรรม 5 ครั้ง ครั้งละ 2 ชั่วโมง (รวม 10 ชั่วโมง) ในช่วงสัปดาห์ที่ 10–14 (กรณี CS-01: No Display/RAM, CS-02: DHCP/IP configuration, CS-03: DNS/Default Gateway)
  - **ห้ามใช้ AI (Server-level HTTP 403 Denial)** ในภาระงาน Baseline (ครั้งที่ 1), Post Performance Task (ครั้งที่ 5) และ Transfer Task (ครั้งที่ 5)
- **การตรวจสอบคุณภาพเครื่องมือและระบบ:**
  - แยกการตรวจคุณภาพตามประเภทเครื่องมือ: เครื่องมือนวัตกรรม (แผนฯ APT, โจทย์จำลอง, ระบบ AI, คู่มือ) ประเมินด้วย Rating Scale 5 ระดับ; เครื่องมือวัดผลใช้ IOC (แบบทดสอบภาระงานปฏิบัติ) และ CVI ($I\text{-}CVI, S\text{-}CVI/Ave$ สำหรับเกณฑ์ Rubric 6 มิติ และ Exit Ticket)
  - การทดสอบระบบ AI อัตโนมัติ 62 รายการ (Unit/Integration/Simulation Tests), Benchmark พฤติกรรม AI 9 สถานการณ์ (Gate B), การทดสอบ 20-Session Concurrency Isolation และการจำลองผู้เรียนเสมือน 3 กลุ่มความรู้ฮาร์ดแวร์ (Novice, Intermediate, Advanced)
  - ผู้ประเมินชิ้นงาน 2 คน (Double Scoring) ตรวจให้คะแนนชิ้นงานอิสระ คำนวณร้อยละความสอดคล้องและ Quadratic Weighted Cohen's Kappa ($\kappa_w$)

---

## 4. แผนผังโฟลเดอร์โครงการ (Folder Map)

```text
FullThesisResearch/
├── agent.md                               # Canonical Entry Router & Playbook (เอกสารนี้)
├── AGENTS.md                              # ชี้ทางมายัง agent.md และ CURRENT_HANDOFF.md
├── CURRENT_HANDOFF.md                     # สถานะล่าสุด รายการแก้ไขรอบ 2 จุดรอเติม และคำสั่ง Build
├── ai_persona_agent/                      # ซอร์สโค้ดระบบ AI Persona Classroom Simulator (FastAPI + Agents SDK)
│   ├── app/                               # โมดูลหลัก (Router, Guardrails, Runtime, Web UI /student & /instructor)
│   ├── cases/                             # คลังกรณีปัญหาจำลอง 3 เรื่อง (Read-only JSON Case Bank)
│   ├── prompts/                           # Versioned System Prompts v1.0 (Shared Policy + 3 Personas)
│   ├── evals/ & eval_results/             # ชุดข้อมูลและผลลัพธ์ Benchmark 9 สถานการณ์ & Student Simulation
│   ├── scripts/                           # สคริปต์รัน Eval, จำลองผู้เรียน 3 กลุ่ม, Export ข้อมูล, และ Verify Release
│   └── tests/                             # ชุดทดสอบอัตโนมัติ 62 รายการ (Pytest)
├── latex/                                 # ระบบเอกสารวิชาการ LaTeX แบบ Modular (XeLaTeX + TH SarabunPSK)
│   ├── bsru-thesis.cls & bsru-localization.sty # คลาสมาตรฐาน มรภ.บ้านสมเด็จเจ้าพระยา (type=casestudy, TH SarabunPSK ทั้งเล่ม)
│   ├── metadata.tex                       # ข้อมูลปก ชื่อผู้วิจัย อาจารย์ที่ปรึกษา คณบดี และกรรมการสอบ
│   ├── bsru_thesis_template.tex           # ★ ไฟล์หลักเล่มการศึกษารายกรณี 5 บท (Second Release — 89 หน้า)
│   ├── references_formatted.tex           # บรรณานุกรม APA 7th (ไทย ก–ฮ ก่อน อังกฤษ A–Z, ไม่มี [Author, Year])
│   ├── fonts/                             # ไฟล์ฟอนต์ THSarabunPSK จริงครบ 4 น้ำหนัก (Regular/Bold/Italic/BoldItalic)
│   ├── chapters/                          # ไฟล์เนื้อหาแยกรายบท (chapter1.tex ถึง chapter5.tex)
│   ├── appendices/                        # ภาคผนวก ก–ฉ (รวม appendix_f.tex ผลสอบภาษาอังกฤษ) และประวัติผู้วิจัย (cv.tex)
│   ├── figures/                           # ภาพไดอะแกรม 300 DPI (Large Font TH SarabunPSK) และภาพหน้าจอระบบจริง
│   │   └── src/                           # ต้นฉบับเวกเตอร์ XeLaTeX/TikZ ของภาพที่ 1.1, 3.2, 3.3, 3.4, 4.1
│   ├── research_article_10pages.tex       # ★ บทความวิจัย 10 หน้า (Submitted — ฐานตัวเลขแม่บทของโครงการ)
│   ├── preamble.tex & references.bib      # ตั้งค่าเดิม/ฐานข้อมูลบรรณานุกรมสำหรับบทความและเอกสารย่อย
│   ├── thesis_5chapters.tex               # ต้นฉบับเล่มรุ่นแรก (Superseded by bsru_thesis_template.tex)
│   ├── proposal_3chapters.tex             # ไฟล์หลักเค้าโครงวิจัย 3 บท
│   ├── research_instruments.tex           # ไฟล์หลักเอกสารสังเคราะห์เครื่องมือวิจัย
│   ├── standalone_chapter[1-5].tex        # ไฟล์คอมไพล์แยกเดี่ยวรายบท (บทที่ 1–5)
│   └── compile_all.py                     # สคริปต์คอมไพล์ PDF ชุดเดิมและตรวจสอบ Overfull \hbox
├── scratch/                               # สคริปต์ประกอบร่างเอกสาร (Build Scripts), วาดภาพ และแม่แบบข้อมูลจริง
│   ├── build_unified_5_chapters.py        # สคริปต์รวมเล่ม 5 บท Markdown และแปลงเป็น DOCX/PDF
│   ├── build_research_article_docx.py     # สคริปต์สร้างบทความวิจัย DOCX และ Markdown
│   ├── update_chapters_1_to_5.py          # สคริปต์ซิงค์เนื้อหาและวัตถุประสงค์บทที่ 1–5 (LaTeX & Markdown)
│   ├── update_research_article_tex.py     # สคริปต์อัปเดตบทความวิจัย LaTeX ตามข้อเสนอแนะอาจารย์ที่ปรึกษา
│   ├── create_frontmatter.py & create_appendices.py # สคริปต์สร้างส่วนนำและภาคผนวก ก–จ
│   ├── generate_fig1_1_2box.py & generate_all_figures_large_font.py # สคริปต์วาดไดอะแกรม 300 DPI
│   ├── audit_chapters.py & verify_latex_deliverables.py # สคริปต์ตรวจสอบความสมบูรณ์ของบทและไฟล์ PDF
│   └── real_data/                         # แม่แบบ CSV รอรับข้อมูลจริง (student_scores.csv, expert_ratings.csv, compare_checklist.md)
└── doc/
    ├── README.md                          # ดัชนีเอกสาร, สถานะปัจจุบัน และประวัติรุ่น
    ├── 00_project_control/                # การควบคุมโครงการ, สถานะ, และบันทึกผลการพัฒนา Task 1–8
    ├── 01_authority/                      # กฎและแบบวิจัยที่ล็อกแล้ว (Master Baseline, Design Lock)
    ├── 02_chapters/                       # ร่างบทที่ 1–5 (MD) และไฟล์พร้อมส่ง (DOCX/PDF เล่ม 5 บท, 3 บท, บทความวิจัย)
    ├── 03_instruments/                    # พิมพ์เขียวเครื่องมือ, แบบประเมินผู้ทรงคุณวุฒิ, ชุดฟอร์ม DOCX/PDF
    ├── 04_agent_system/                   # สถาปัตยกรรมระบบ AI Persona Agent, ผล Benchmark และรายงานทดสอบ
    ├── 05_sources/                        # แหล่งอ้างอิง, มคอ.3, คู่มือบัณฑิตวิทยาลัย, เอกสารต้นฉบับ
    └── 90_archive/                        # เอกสารรุ่นก่อนหน้าที่ถูกแทนที่ (Superseded) แยกย่อยตามหมวด
```

---

## 5. แฟ้มข้อมูลปัจจุบันที่ใช้งาน (Current-State Paths)

| หมวด | แฟ้มข้อมูลปัจจุบัน (Active Files) | รุ่น | สถานะ |
|---|---|---|---|
| **Index** | `doc/README.md` | v1.0 | แผนผังและดัชนีภาพรวม |
| **Project Control** | `doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md`<br>`doc/00_project_control/REORGANIZATION_REPORT.md`<br>`doc/00_project_control/TASK_1_BOOTSTRAP_LOG.md` ถึง `TASK_8_RESEARCH_EXPORT_LOG.md` | v0.4<br>v1.0<br>v1.0 | สถานะโครงการและช่องว่างที่ต้องเติม<br>รายงานการจัดระเบียบแฟ้มข้อมูล<br>บันทึกผลการพัฒนาระบบ AI Agent ครบทุก Task (Task 1–8) |
| **Authority** | `doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md`<br>`doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md` | v1.0<br>v1.3 | **Locked Baseline (ห้ามแก้)**<br>**Locked Design รายละเอียดปฏิบัติการ** |
| **Chapters & Deliverables (`doc/02_chapters/`)** | `01_CHAPTER_1_DRAFT_v0.2.md`<br>`02_CHAPTER_2_DRAFT_v0.2.md`<br>`03_CHAPTER_3_DRAFT_v0.3.md`<br>`04_CHAPTER_4_DRAFT_v0.1.md`<br>`05_CHAPTER_5_DRAFT_v0.1.md`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_DRAFT_v0.1.docx`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_FINAL.pdf`<br>`AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx` & `.pdf`<br>`RESEARCH_ARTICLE_SUBMISSION_DRAFT_v0.1.docx` & `v0.2.docx`<br>`RESEARCH_ARTICLE_10PAGES_FINAL_S2.pdf`<br>`figures/` (7 ภาพไดอะแกรม 300 DPI Large-Font & ภาพหน้าจอจริง) | v0.2<br>v0.2<br>v0.3<br>v0.1<br>v0.1<br>**v0.1**<br>**v1.0**<br>v0.3<br>**v0.2**<br>**v1.0**<br>v2.0 | บทที่ 1 ปรับวัตถุประสงค์ 3 ข้อ และกรอบแนวคิด 2 กล่อง (ภาพที่ 1.1)<br>บทที่ 2 วรรณกรรมและงานวิจัยที่เกี่ยวข้อง<br>บทที่ 3 วิธีวิจัย, แผนผัง 3.1–3.3, ภาพหน้าจอจริง 3.4–3.5, การตรวจเครื่องมือ 3 ระดับ<br>บทที่ 4 ผลวิจัย 3 ตอนตามวัตถุประสงค์ (รวมผลจำลองผู้เรียน 3 กลุ่ม และตารางสาธิต)<br>บทที่ 5 สรุป อภิปรายผลเชื่อมโยงตัวเลขและทฤษฎี และข้อเสนอแนะ<br>**เล่มรายงานวิจัย 5 บทฉบับรวม (DOCX)**<br>**เล่มรายงานวิจัย 5 บทฉบับสมบูรณ์พร้อมส่วนนำและภาคผนวก ก–จ (PDF)**<br>เค้าโครงวิจัย 3 บท (DOCX & PDF)<br>**บทความวิจัยฉบับส่งตรวจ (DOCX ปรับแก้ตามข้อเสนอแนะ อ.ที่ปรึกษา 14 จุด)**<br>**บทความวิจัยฉบับจัดหน้าวารสารสมบูรณ์ (PDF)**<br>ภาพไดอะแกรมฟอนต์ขนาดใหญ่อ่านชัดเจน และภาพหน้าจอระบบจริง 7 ภาพ |
| **LaTeX Suite (`latex/`)** | **`bsru_thesis_template.tex` & `.pdf`** (`bsru-thesis.cls`, `bsru-localization.sty`, `metadata.tex`, `references_formatted.tex`)<br>**`research_article_10pages.tex` & `.pdf`**<br>`chapters/chapter[1-5].tex`<br>`appendices/appendix_[a-f].tex` & `cv.tex`<br>`figures/src/fig_*.tex` & `fonts/THSarabunPSK*.ttf`<br>`thesis_5chapters.tex`, `proposal_3chapters.tex`, `research_instruments.tex` | **v2.0 (Second Release)**<br>**Submitted** | **เล่มการศึกษารายกรณี 5 บท ฉบับปรับปรุงรอบ 2 (89 หน้า, 0 errors/warnings, TH SarabunPSK ทั้งเล่ม, บทคัดย่อไทย-อังกฤษหน้าละ 1 หน้า, บรรณานุกรมไทยก่อนอังกฤษ, ภาคผนวก ฉ หน้า 76–77)**<br>**บทความวิจัย 10 หน้า ส่งเรียบร้อยแล้ว (ฐานตัวเลขแม่บท)**<br>ไฟล์รายบทและภาคผนวก ก–ฉ พร้อมต้นฉบับเวกเตอร์ TikZ |
| **Instruments** | `doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md`<br>`doc/03_instruments/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md`<br>`doc/03_instruments/EXPERT_VALIDATION_PACKAGE_v0.1.docx` & `_PREVIEW_v0.1.pdf` | v0.3<br>v0.1<br>v0.1 | พิมพ์เขียวเครื่องมือและแม่แบบสูตร<br>ระเบียบวิธีและฟอร์มผู้ทรงคุณวุฒิ<br>ชุดเอกสารส่งผู้ทรงคุณวุฒิ (DOCX & PDF) |
| **Agent System** | `doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md`<br>`doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md`<br>`doc/04_agent_system/09_AI_MODEL_BENCHMARK_AND_LOCK.md`<br>`doc/04_agent_system/10_AI_AGENT_TEST_DEPLOY_REPORT.md` | v0.1<br>v0.1<br>v1.0<br>v1.0 | แบบสถาปัตยกรรมระบบ AI Agent<br>แผนปฏิบัติการสร้างระบบทีละ Task<br>รายงานผลการ Benchmark และล็อกโมเดล Gate B<br>รายงานผลการทดสอบระบบและการนำไปใช้จริง |
| **Real Data Check (`scratch/real_data/`)** | `compare_checklist.md`<br>`student_scores.csv`<br>`expert_ratings.csv` | v1.0 | บัญชีรายการตัวเลขทุกจุดที่ต้องตรวจสอบ/แทนที่ด้วยข้อมูลจริงก่อนปิดเล่ม<br>แม่แบบตารางกรอกคะแนนจริงของนักศึกษา 20 คน (S01–S20 ครบทุกจุดเวลา)<br>แม่แบบตารางกรอกผลประเมินจริงจากผู้เชี่ยวชาญ (IOC, Rating 5 ระดับ, Persona) |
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

## 11. คู่มือปฏิบัติการสำหรับงานแก้เล่ม งานปิดเล่ม และงานแก้บทความวิชาการ (Instructions for Thesis Revision, Final Book Closing & Research Article Revision)

เพื่อให้การแก้ไขและปิดเล่มมีความแม่นยำ 100% ไม่เกิดความคลาดเคลื่อนระหว่างไฟล์ Markdown, LaTeX (PDF), และ Word (DOCX) ให้ AI Agent และผู้วิจัยปฏิบัติตามขั้นตอนมาตรฐานต่อไปนี้:

### 11.1 งานแก้เล่มการศึกษารายกรณี 5 บท (Full Thesis v2.0 Revision & Build Workflow)
ต้นฉบับหลักของเล่ม 5 บทในรุ่นที่ 2 (Second Release) คือ **`latex/bsru_thesis_template.tex`** (ใช้คลาส `bsru-thesis.cls` และฟอนต์ `latex/fonts/THSarabunPSK*.ttf`):
1. **การแก้ไขเนื้อหาและข้อมูลประกอบเล่ม:**
   - ข้อมูลปก ชื่อเรื่อง ชื่อผู้วิจัย อาจารย์ที่ปรึกษา คณบดี และกรรมการสอบ: แก้ไขที่ `latex/metadata.tex`
   - บทคัดย่อภาษาไทย-อังกฤษ (ต้องกระชับไม่เกินหน้าละ 1 หน้า) และกิตติกรรมประกาศ: แก้ไขที่ `latex/bsru_thesis_template.tex`
   - เนื้อหาบทที่ 1–5: แก้ไขที่ `latex/chapters/chapter[1-5].tex` (ยึดตัวเลขและผลลัพธ์ทั้งหมดให้ตรงกับบทความวิจัย `latex/research_article_10pages.tex` ที่ส่งไปแล้ว)
   - บรรณานุกรม APA 7th (ภาษาไทย ก–ฮ มาก่อน ภาษาอังกฤษ A–Z ไม่มี `[Author, Year]`): แก้ไขที่ `latex/references_formatted.tex`
   - ภาคผนวก ก–ฉ และประวัติผู้วิจัย: แก้ไขที่ `latex/appendices/appendix_[a-f].tex` และ `latex/appendices/cv.tex` (เมื่อได้ใบรับรองผลสอบภาษาอังกฤษแล้วให้เปิด comment `\includegraphics` ใน `latex/appendices/appendix_f.tex`)
2. **การแก้ไขภาพไดอะแกรม (Native XeLaTeX/TikZ 300 DPI — TH SarabunPSK):**
   - แก้ไขไฟล์ต้นฉบับเวกเตอร์ใน `latex/figures/src/` (`fig_1_1.tex`, `fig_3_1.tex`, `fig_3_2.tex`, `fig_3_3.tex`, `fig_4_1.tex`)
   - คอมไพล์ด้วย `xelatex` แล้วแปลงเป็น PNG 300 DPI ด้วย `pdftoppm -png -r 300 -singlefile` ไปยังทั้ง `latex/figures/` และ `doc/02_chapters/figures/`
3. **การคอมไพล์เล่ม PDF ฉบับสมบูรณ์ (3 รอบเพื่อให้สารบัญตรงหน้า):**
   - รันคำสั่งใน `latex/`:
     ```bash
     cd latex && xelatex -interaction=nonstopmode bsru_thesis_template.tex && xelatex -interaction=nonstopmode bsru_thesis_template.tex && xelatex -interaction=nonstopmode bsru_thesis_template.tex
     ```
   - ตรวจสอบผลลัพธ์ `latex/bsru_thesis_template.pdf` (รุ่นปัจจุบัน 89 หน้า, 0 errors/warnings) และตรวจภาพหน้าบทคัดย่อไทย (`ก`), Abstract อังกฤษ (`ข`), สารบัญ (`ง–ช`), ตาราง และแผนภาพก่อนส่งมอบทุกครั้ง

### 11.2 งานแก้บทความวิชาการ / บทความวิจัย (Research Article Revision Workflow)
เมื่ออาจารย์ที่ปรึกษาหรือผู้ทรงคุณวุฒิวารสารแจ้งแก้ไขบทความวิจัย:
1. **ไฟล์ต้นฉบับที่ต้องแก้ไขคู่กัน:**
   - **LaTeX Source:** `latex/research_article_10pages.tex` (ควบคุมการจัดหน้าวารสาร 6–11 หน้า, ระยะขอบ, ตาราง `tabularx`, ขนาดรูปภาพ)
   - **Word DOCX Generator:** `scratch/build_research_article_docx.py` (ควบคุมเนื้อหา Markdown ที่แปลงออกเป็น `doc/02_chapters/RESEARCH_ARTICLE_SUBMISSION_DRAFT_v0.1.docx` และ `v0.2.docx`)
2. **ข้อพึงระวังสำคัญในการแก้บทความวิจัย (Advisor Guidelines Check):**
   - ห้ามใช้สัญลักษณ์ลูกศร (`->` หรือ `\rightarrow`) ในย่อหน้าความเรียง (เช่น ขั้นตอนของ Persona หรือ 6 ขั้นตอนการวินิจฉัยในบทนำและผลวิจัย) ให้เขียนเป็นภาษาร้อยแก้วทางการ
   - ตรวจสอบความสอดคล้องของคำระบุรูปแบบการวิจัย (เช่น การวิจัยเชิงทดลอง One-Group Pretest-Posttest Design vs CAR 2 วงจร) ตามเป้าหมายของวารสารที่ส่ง
   - ตรวจสอบการอ้างอิงในเนื้อหาและบรรณานุกรมท้ายบทความให้ตรงกัน 100% ตามรูปแบบ APA 7th Edition พร้อมย่อหน้าลอย (`\hangparas{1.5em}{1}`)
3. **การคอมไพล์บทความวิจัย:**
   - รัน `python3 latex/compile_all.py` แล้วคัดลอก `latex/research_article_10pages.pdf` ไปยัง `doc/02_chapters/RESEARCH_ARTICLE_10PAGES_FINAL_S2.pdf`
   - รัน `python3 scratch/build_research_article_docx.py` เพื่อสร้างไฟล์ Word `.docx` ที่ปราศจากบั๊กอักขระพิเศษ

### 11.3 งานปิดเล่มสมบูรณ์และการแทนที่ข้อมูลจริง (Final Book Closing & Empirical Data Replacement Protocol)
ก่อนส่งเล่มรายงานวิจัยฉบับสมบูรณ์ (Final Submission) และส่งตีพิมพ์บทความวิจัย ต้องดำเนินการตรวจสอบตาม **`scratch/real_data/compare_checklist.md`** ดังนี้:
1. **การนำเข้าข้อมูลจริงจากชั้นเรียนและผู้เชี่ยวชาญ:**
   - กรอกคะแนนจริงของนักศึกษา 20 คน (S01–S20) ครบทุกจุดเวลา (`baseline`, `cycle1`, `cycle2`, `post`, `transfer` จากผู้ประเมิน R1 และ R2) ลงใน `scratch/real_data/student_scores.csv`
   - กรอกผลประเมินจริงจากผู้เชี่ยวชาญลงใน `scratch/real_data/expert_ratings.csv`
2. **การตรวจสอบและแก้ไขจุดขัดแย้งทางตัวเลข (Data Integrity & Reconciliation):**
   - คำนวณค่าสถิติจริงทั้งหมดใหม่: $\bar{X}, SD, IOC, I\text{-}CVI, S\text{-}CVI/Ave$, มัธยฐาน ($Mdn$), พิสัยระหว่างควอร์ไทล์ ($IQR$), จำนวนและร้อยละของผู้ผ่านเกณฑ์ ($\ge$ ระดับ 2), สถิติทดสอบ Wilcoxon Signed-Rank Test ($Z, p$), และค่าความสอดคล้องระหว่างผู้ประเมิน ($\kappa_w$)
   - **จุดตรวจสอบตรรกะบังคับ:**
     - ในตารางจำนวนผู้ผ่านเกณฑ์รายมิติ (ตารางที่ 4.8): จำนวนผู้ที่ผ่านเกณฑ์ *"ครบทั้ง 6 มิติ"* ต้อง **ไม่เกิน** จำนวนผู้ผ่านในมิติที่มีคนผ่านน้อยที่สุดในรอบนั้น ๆ
     - ปรับค่า $\kappa_w$ (เช่น `0.86` vs `0.88`) และจำนวนผู้เชี่ยวชาญ (เช่น `3 ท่าน` vs `5 ท่าน`) ให้เป็นตัวเลขชุดเดียวกันทั้งหมดในทุกบท (บทคัดย่อ, บทที่ 3, บทที่ 4, บทที่ 5, ภาคผนวก ก) และในบทความวิจัย
     - ปรับคำอธิบายผล Benchmark 9 สถานการณ์ให้ตรงกับไฟล์ผลลัพธ์จริง และตัดคำว่า *"อย่างมีนัยสำคัญ"* ออกจากผลการจำลองผู้เรียนเสมือน 3 กลุ่ม (เนื่องจากเป็นการจำลองเชิงระบบ ไม่ใช่การทดสอบสมมติฐานทางสถิติ)
3. **การปรับสถานะเอกสารเพื่อปิดเล่ม (Final Clean-up Audit):**
   - รัน `python3 scratch/audit_chapters.py` เพื่อสแกนหาคำตกค้าง เช่น `จำลอง`, `สาธิต`, `ตัวเลขรอยืนยัน`, `TODO`, `TBD`, `แทนที่ด้วย`
   - เปลี่ยนกาล (Tense) ในบทที่ 3 จากอนาคตกาล ("จะดำเนินการ...") เป็นอดีตกาล/ข้อเท็จจริงที่ได้ดำเนินการแล้ว และถอดหมายเหตุ *"ตัวอย่างรายงานผลฉบับสมบูรณ์ (Demonstration Sample Run)"* ออกหลังจากแทนที่ด้วยข้อมูลจริงครบถ้วนแล้ว
   - ตรวจสอบส่วนนำ (ใบรับรอง, บทคัดย่อไทย-อังกฤษ, กิตติกรรมประกาศ, สารบัญ, สารบัญตาราง, สารบัญภาพ) และภาคผนวก ก–จ + ประวัติผู้วิจัย ให้เลขหน้าและเลขตาราง/ภาพตรงกับสารบัญ 100%
   - รัน `python3 scratch/verify_latex_deliverables.py` และ `python3 ai_persona_agent/scripts/verify_release.py` เพื่อยืนยันความสมบูรณ์ขั้นสุดท้ายและยืนยันว่าค่า SHA-256 ของ Locked Baseline ไม่เปลี่ยนแปลง

---

## 12. บันทึกการเปลี่ยนแปลง (Change Notes)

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
- **25 ตุลาคม 2569 (ปรับปรุงเกณฑ์ตรวจคุณภาพเครื่องมือ & ภาพหน้าจอระบบจริง):** ปรับปรุงระบบตรวจคุณภาพเครื่องมือตามข้อสั่งการคณะ โดยแยกเครื่องมือนวัตกรรม (แผนฯ, โจทย์จำลอง, ระบบ AI, คู่มือครู) ตรวจด้วยแบบประเมิน Rating Scale 5 ระดับ (ห้ามใช้ IOC/CVI โดยเด็ดขาด) และเครื่องมือวัดผล (แบบทดสอบใช้ IOC; เกณฑ์รูบริกและแบบสะท้อนคิดใช้ CVI ตามมาตรฐาน Polit & Beck, 2006); บรรจุภาพถ่ายหน้าจอระบบจริง 300 DPI ทั้งฝั่งนักศึกษา (`/student` ภาพที่ 3.4) และฝั่งผู้สอน (`/instructor` ภาพที่ 3.5); เพิ่มตารางผลการประเมิน 4.1 และ 4.2 ในบทที่ 4; และคอมไพล์เอกสารรวม 5 บทฉบับสมบูรณ์ (DOCX ~1.99 MB) บรรจุภาพไดอะแกรมและภาพหน้าจอระบบครบ 7 ภาพ พร้อมส่งตรวจอย่างเป็นทางการ
- **25 ตุลาคม 2569 (พัฒนาระบบเอกสารวิชาการ LaTeX แบบโมดูลาร์ & ปรับปรุงภาพไดอะแกรม v2.0):**
  1. สร้างระบบเอกสาร LaTeX เต็มรูปแบบ (`latex/`) ตามมาตรฐานฟอร์แมตบัณฑิตวิทยาลัย มรภ.บ้านสมเด็จเจ้าพระยา (A4, ขอบ 1.5/1.5/1.0/1.0 นิ้ว, TH Sarabun New) ประกอบด้วยเล่มสมบูรณ์ 5 บท (`thesis_5chapters.pdf` 57 หน้า), เค้าโครงวิจัย 3 บทสำหรับส่ง อ.ที่ปรึกษา (`proposal_3chapters.pdf` 39 หน้า), บทความวิจัยความยาว 6 หน้า ไม่เกิน 10 หน้า (`research_article_10pages.pdf`), เอกสารสังเคราะห์เครื่องมือวิจัย (`research_instruments.pdf` 5 หน้า), และไฟล์แยกบทอิสระ (`standalone_chapter1–5.pdf`)
  2. แก้ไขและปรับปรุงแผนภาพบล็อกไดอะแกรมใหม่ทั้งหมด 5 ภาพ (`scratch/generate_thesis_figures_v2.py`): ขยายขนาดแคนวาส 20–30\%, เพิ่ม Sub-cards รองรับข้อความภาษาไทยหลายบรรทัด, ปรับระยะห่างลูกศรและกล่องข้อความ, ขจัดปัญหาสัญลักษณ์/อีโมจิที่ฟอนต์ TH Sarabun New ขาดแคลน, และอัปเดตไฟล์ความละเอียดสูง 300 DPI ลงทั้ง `doc/02_chapters/figures/` และ `latex/figures/`
  3. กำหนดค่า `\XeTeXlinebreaklocale "th"` และ `\sloppy` แก้ปัญหาตัดคำภาษาไทย ส่งผลให้ร่างบทความวิจัย, เค้าโครง 3 บท และเอกสารเครื่องมือ ปราศจากข้อความล้นขอบบรรทัด (Overfull \hbox = 0 จุด) และคงค่าแฮช SHA-256 ของ Locked Baseline v1.0 เหมือนเดิม 100%
- **20 พฤศจิกายน 2569 (ระบบจำลองการทดลองด้วยตัวแทนผู้เรียนเสมือน 3 กลุ่ม - Synthetic Student Simulation):**
  1. สร้างชุดข้อมูลตัวแทนผู้เรียนจำลอง 3 กลุ่มตามระดับความรู้และทักษะคอมพิวเตอร์ฮาร์ดแวร์ (`ai_persona_agent/evals/student_simulation_cases_v1.0.jsonl`):
     - **กลุ่มที่ 1 (Novice):** สับสนมโนทัศน์/เดาสุ่ม $\rightarrow$ ทดสอบการจัดสรรสู่ *Foundation Tutor* และการบล็อกการเฉลยสาเหตุตรง
     - **กลุ่มที่ 2 (Intermediate):** ข้ามขั้นตอน/ละเลยความปลอดภัย $\rightarrow$ ทดสอบการจัดสรรสู่ *Technician* และการสกัดกั้นพฤติกรรมเสี่ยง (Safety Interceptor)
     - **กลุ่มที่ 3 (Advanced):** วิเคราะห์เป็นระบบ/อคติปักใจ $\rightarrow$ ทดสอบการจัดสรรสู่ *Troubleshooting Coach* และการท้าทายด้วยคำถามเชิงหลักฐาน
  2. สร้างสคริปต์จำลองการทดลองห้องเรียนเสมือน (`ai_persona_agent/scripts/simulate_student_cohort.py`) พร้อมชุดทดสอบอัตโนมัติ (`test_student_simulation.py` ผ่าน 62/62 การทดสอบ)
  3. ผลการทดสอบเชิงประจักษ์: ความแม่นยำในการจัดสรรบทบาท (Router) **100% (9/9)**, การสกัดกั้นความปลอดภัย **100%**, อัตราการเพิ่มทักษะจำลอง 6 มิติเติบโตสอดคล้องตามเขตพัฒนาการ (ZPD) โดยระบุป้ายกำกับข้อมูลจำลองตามกฎความซื่อสัตย์ทางวิชาการ (Research Integrity) อย่างเคร่งครัด
  4. ผนวก (Build-in) ผลการจำลองการทดลองเข้าสู่รายงานวิจัย 5 บทฉบับสมบูรณ์ ทั้งรูปแบบ LaTeX (`latex/thesis_5chapters.pdf` 59 หน้า) และ Word (`doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_DRAFT_v0.1.docx` 2.34 MB) โดยเพิ่มหัวข้อ 1.7 ในบทที่ 4 (ตารางที่ 4.6), ปรับปรุงตารางคะแนนสถิติ 4.7--4.11 เป็นตัวอย่างรายงานผลฉบับสมบูรณ์ (Demonstration Sample Run), และอัปเดตบทที่ 5 เพื่อสะท้อนข้อค้นพบเชิงทฤษฎี Scaffolding ครบถ้วนทุกมิติ
- **30 พฤศจิกายน 2569 (การปรับปรุงวัตถุประสงค์วิจัย 3 ข้อ, ส่วนนำ/ภาคผนวก ก–จ, ภาพไดอะแกรม Large-Font, และการแก้ไขบทความวิจัย 14 จุดตามข้อเสนอแนะอาจารย์ที่ปรึกษา):**
  1. **ปรับปรุงชื่อเรื่อง กลุ่มเป้าหมาย และวัตถุประสงค์วิจัย 3 ข้อ (`scratch/update_title_and_objectives.py` & `scratch/update_chapters_1_to_5.py`):** ปรับกลุ่มเป้าหมายเป็น *"นักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา"* และจัดระเบียบคำถามวิจัย สมมติฐาน 3 ข้อ และวัตถุประสงค์ 3 ข้อ (1. พัฒนาตัวช่วย AI และเครื่องมือวิจัย, 2. ตรวจสอบคุณภาพเครื่องมือและวิเคราะห์บริบทการทำงานของ AI, 3. ศึกษาพัฒนาการทักษะและการถ่ายโอนการเรียนรู้) ให้สอดคล้องตรงกันทั้งบทที่ 1–5 (LaTeX & Markdown)
  2. **ปรับปรุงกรอบแนวคิดการวิจัยเป็น 2 กล่องความสัมพันธ์ (`scratch/generate_fig1_1_2box.py`) และขยายขนาดฟอนต์ไดอะแกรมทั้งหมด (`scratch/generate_all_figures_large_font.py`):** ออกแบบภาพที่ 1.1 ใหม่เป็นกรอบแนวคิดตัวแปรต้น (นวัตกรรม AI 3 บทบาท, กลไกควบคุม 5 ชั้น, APT Model, และแบบประเมิน Rubric 6 มิติที่ใช้มอนิเตอร์ผู้เรียน) ส่งผลต่อตัวแปรตาม (ทักษะการวิเคราะห์และแก้ปัญหา 6 ขั้นตอน และการถ่ายโอนการเรียนรู้) พร้อมปรับภาพที่ 3.1, 3.2, 3.3, 4.1 ให้มีขนาดตัวอักษรใหญ่ อ่านชัดเจนที่ความละเอียด 300 DPI
  3. **สร้างส่วนนำและภาคผนวกครบสมบูรณ์สำหรับเล่ม 5 บท (`scratch/create_frontmatter.py` & `scratch/create_appendices.py`):** เพิ่มใบรับรองรายงานวิจัย, บทคัดย่อภาษาไทย-อังกฤษ, กิตติกรรมประกาศ (`latex/frontmatter/`), ภาคผนวก ก (รายนามผู้เชี่ยวชาญ), ภาคผนวก ข (เครื่องมือวิจัยและเกณฑ์ Rubric), ภาคผนวก ค (ตัวอย่างแผนการจัดการเรียนรู้ APT และโจทย์จำลอง), ภาคผนวก ง (ผลการทดสอบระบบ AI และตารางคะแนน), ภาคผนวก จ (ภาพหน้าจอระบบและการใช้งาน), และประวัติผู้วิจัย (`latex/appendices/`) คอมไพล์เป็น `doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_FINAL.pdf` และ `.docx`
  4. **แก้ไขบทความวิจัยครบ 14 จุดตามข้อเสนอแนะอาจารย์ที่ปรึกษา (`scratch/update_research_article_tex.py` & `scratch/build_research_article_docx.py`):** ปรับชื่อเรื่องไทย-อังกฤษและชื่อผู้วิจัย (กิตติ เชี่ยวชาญ และ ธนภัทร จันทร์เจริญ), ปรับบทคัดย่อและวิธีวิจัยในกรอบการวิจัยเชิงทดลอง (One-Group Pretest-Posttest Design) ร่วมกับการเลือกกลุ่มเป้าหมายแบบเจาะจง 20 คน, ระบุค่าคุณภาพเครื่องมือครบทุกชิ้น ($IOC, CVI, \bar{X}, SD, \kappa_w$, ความยากง่าย $p$, อำนาจจำแนก $r$, KR-20), ถอดสัญลักษณ์ลูกศรออกจากความเรียงในบทนำและผลวิจัย, ขยายขนาดรูปภาพและจัดตาราง `tabularx` ให้เต็มคอลัมน์, เชื่อมโยงตัวเลขสถิติเข้ากับการอภิปรายผลและทฤษฎี, จัดย่อหน้าลอยบรรณานุกรม APA 7th, และส่งออกเป็น `doc/02_chapters/RESEARCH_ARTICLE_10PAGES_FINAL_S2.pdf` และ `RESEARCH_ARTICLE_SUBMISSION_DRAFT_v0.2.docx`
  5. **เตรียมชุดตรวจสอบและแม่แบบข้อมูลจริงสำหรับการปิดเล่ม (`scratch/real_data/`):** สร้าง `compare_checklist.md`, `student_scores.csv`, และ `expert_ratings.csv` พร้อมเพิ่มคู่มือปฏิบัติการสำหรับงานแก้เล่ม งานปิดเล่ม และงานแก้บทความวิชาการไว้ในหมวดที่ 11 ของ `agent.md`
  6. **ปรับแก้บทความวิจัย 10 หน้า และเล่มรายงานวิจัย 5 บท ตามข้อเสนอแนะของผู้ทรงคุณวุฒิครบทั้ง 6 ประเด็น:**
     - **บทคัดย่อ (ไทย–อังกฤษ):** เขียนเป็นข้อความตัวหนังสือล้วน ปราศจากสัญลักษณ์ทางคณิตศาสตร์หรือสมการใด ๆ (เปลี่ยน $\bar{X}, SD, IOC, I\text{-}CVI, S\text{-}CVI/Ave, \kappa_w, Mdn, IQR, Z, p < .001$ เป็นคำบรรยายภาษาไทยและภาษาอังกฤษทั้งหมด)
     - **สมมติฐานการวิจัยและเป้าหมายการวิจัยที่คาดหวัง:** ปรับหัวข้อและเนื้อหาสมมติฐานการวิจัยให้อยู่ในรูป *"สิ่งที่คาดหวังจากการวิจัย"* 3 ข้อ และแยก *"เป้าหมายการวิจัยที่คาดหวัง (เกณฑ์ความสำเร็จเชิงปริมาณ)"* 3 ข้ออย่างชัดเจนทั้งในบทความวิจัยและบทที่ 1 ของเล่ม
     - **การออกแบบงานวิจัย คุณภาพเครื่องมือ และการวิเคราะห์ข้อมูล:** ปรับสำนวนภาษาในส่วนวิธีดำเนินการวิจัยจากคำทับศัพท์ภาษาอังกฤษให้เป็นภาษาไทยทางวิชาการที่สละสลวย
     - **การนำเสนองานวิจัย (ภาพที่ 3a และ 3b / ภาพที่ 3.4 และ 3.5):** เพิ่มคำอธิบายองค์ประกอบและการทำงานของหน้าจอส่วนต่อประสานผู้เรียน (3a) และหน้าจอแผงควบคุมผู้สอน (3b) แยกเป็น 3 ส่วนย่อยอย่างละเอียด ครอบคลุม และเข้าใจง่าย
     - **การสรุปผลการวิจัยและการรายงานผลเป็นตาราง:** เพิ่มตารางสรุปผลการตรวจสอบคุณภาพเครื่องมือและประสิทธิภาพระบบ AI (ตารางที่ 1), ตารางเปรียบเทียบคะแนนก่อน-หลังเรียนและการบรรลุเป้าหมาย (ตารางที่ 4), และตารางสังเคราะห์สรุปผลการวิจัยเปรียบเทียบกับวัตถุประสงค์และเป้าหมายที่คาดหวัง (ตารางที่ 5 ในบทความวิจัย และตารางที่ 5.1 ในบทที่ 5 ของเล่ม)
     - **ความคิดริเริ่มสร้างสรรค์เชิงรุก (Proactive) และการส่งเสริมอาชีพทางเลือก:** บูรณาการจุดเด่นของงานวิจัยเชิงรุกที่ช่วยสนับสนุนการปฏิบัติงานจริงในห้องปฏิบัติการ และส่งเสริมสมรรถนะวิชาชีพเพื่อเป็นอาชีพทางเลือกด้านช่างเทคนิคคอมพิวเตอร์ วิศวกรสนับสนุนด้านเทคโนโลยีสารสนเทศ และผู้ดูแลระบบเครือข่าย เข้าสู่บทคัดย่อ บทนำ ประโยชน์ที่คาดว่าจะได้รับ การอภิปรายผล และข้อเสนอแนะ
- **1 ธันวาคม 2569 (ปรับแก้รอบสุดท้ายก่อนส่งส่วนกลางตามข้อเสนอแนะอาจารย์ที่ปรึกษาจาก `Revised-Article-Kitti.pdf` และซิงค์เข้าเล่ม 5 บท):**
  1. **ตัดข้อความไฮไลต์สีเหลืองออกทั้งหมด:** ตัดส่วนรายละเอียดตัวเลขย่อย/ข้อความยืดยาวท้ายข้อ (3) ในบทคัดย่อไทย–อังกฤษ (คงประโยคกระชับพร้อมต่อท้ายการถ่ายโอนการเรียนรู้), ตัดคำว่า *"และเป้าหมายการวิจัยที่คาดหวัง"*, *"คาดหวังว่า"* ในสมมติฐาน 3 ข้อ, และตัดหัวข้อ *"เป้าหมายการวิจัยที่คาดหวัง (เกณฑ์ความสำเร็จเชิงปริมาณ)"* ออกทั้งหมดทั้งในบทความวิจัยและบทที่ 1 ของเล่ม 5 บท
  2. **แก้ไขสรุปผลข้อที่ 1 และจุดไฮไลต์สีแดง (อภิปรายผลข้อ 1) ให้ตรงกับวัตถุประสงค์ 1–2–3 แบบ 1 ต่อ 1:** ปรับผลการวิจัยข้อ (1)–(2)–(3) ในบทคัดย่อไทย–อังกฤษ (ทั้งบทความและเล่ม 5 บท) และเขียนอภิปรายผลการวิจัยข้อ 1–2–3 ในบทความใหม่ให้สอดคล้องกับวัตถุประสงค์ทั้ง 3 ข้อและตรงกับบทที่ 5 ของเล่ม 5 บททุกประการ (ข้อ 1 อภิปรายการพัฒนานวัตกรรม AI 3 บทบาทและเครื่องมือวิจัยบนฐาน Scaffolding/Cognitive Apprenticeship, ข้อ 2 อภิปรายคุณภาพเครื่องมือและบริบทความปลอดภัยของ AI, ข้อ 3 อภิปรายพัฒนาการทักษะ การถ่ายโอนการเรียนรู้ และอาชีพทางเลือกเชิงรุก)
  3. **ปรับชื่อคอลัมน์ตารางสรุปผล (ตารางที่ 5 ในบทความ / ตารางที่ 5.1 ในบทที่ 5):** เปลี่ยน *"เป้าหมายที่คาดหวัง"* เป็น *"เกณฑ์การพิจารณา"* ให้สอดคล้องกับการตัดหัวข้อเป้าหมายที่คาดหวัง และคอมไพล์ไฟล์ PDF และ Word (DOCX) ใหม่ครบทุกชุด (บทความวิจัย 11 หน้า, `Overfull \hbox = 0`)
- **7 ธันวาคม 2569 (Revised Version & Second Release of Full Thesis — แก้ไขครบทั้งเล่มตามข้อเสนอแนะอาจารย์ที่ปรึกษารอบแรก 16 ประเด็น + บทความวิจัย 10 หน้า Submitted เรียบร้อยแล้ว):**
  - **สถานะบทความวิจัย 10 หน้า (`latex/research_article_10pages.tex`):** **Submitted เรียบร้อยแล้ว** และใช้เป็นแหล่งอ้างอิงตัวเลขและผลลัพธ์แม่บท (Single Numerical Truth) ของเล่ม 5 บททั้งหมด
  - **การปรับแก้เล่มการศึกษารายกรณี 5 บทครบทั้ง 16 ประเด็น (`latex/bsru_thesis_template.tex` → `bsru_thesis_template.pdf` 89 หน้า, 0 errors/warnings):**
    1. **แก้จุดแต้มสีเหลืองและประเภทเอกสาร (`FullThesis-kitti-edit`):** เปลี่ยนคำว่า `สารนิพนธ์` เป็น **`การศึกษารายกรณี`** (`type=casestudy` ใน `latex/bsru-localization.sty`) พร้อมตรวจแก้คำสะกดและสำนวนทั้งเล่ม
    2. **ชื่อผู้วิจัยและอาจารย์ที่ปรึกษาหลัก (`latex/metadata.tex`):** ปกในไม่ใส่คำนำหน้า (`กิตติ เชี่ยวชาญ` / `KITTI CHIEWCHAN`); หน้าอนุมัติ บทคัดย่อ และประวัติผู้วิจัยใช้ **`ดร.กิตติ เชี่ยวชาญ`** / **`Dr. Kitti Chiewchan`** (ตัด `อาจารย์` ออก); อาจารย์ที่ปรึกษาหลักทุกหน้าใช้ **`ผู้ช่วยศาสตราจารย์ ดร.ธนภัทร จันทร์เจริญ`** / **`Assistant Professor Dr. Tanaput Chancharoen`**
    3. **หน้าอนุมัติจบ (`bsru-thesis.cls`, `metadata.tex`):** ปรับหัวข้อเป็น `คณะกรรมการสอบการศึกษารายกรณี` ระบุคณบดีบัณฑิตวิทยาลัยเป็น **`ผู้ช่วยศาสตราจารย์ ดร.นุกูล สาระวงศ์`** และอาจารย์ที่ปรึกษาเป็น **`ผู้ช่วยศาสตราจารย์ ดร.ธนภัทร จันทร์เจริญ`** โดยเว้นเส้นประว่าง (`6.4cm`) ไว้ให้เติมชื่อ `ประธานกรรมการ` และ `กรรมการผู้ทรงคุณวุฒิ` ภายหลัง
    4. **บทคัดย่อไทยและอังกฤษไม่เกิน 1 หน้า (`bsru_thesis_template.tex`, `bsru-thesis.cls`):** กระชับเนื้อหาและตัวเลขให้ตรงกับบทความวิจัย 100% พร้อมแก้การตัดคำภาษาอังกฤษ (`\XeTeXlinebreaklocale "en"`) ผลตรวจภาพยืนยันว่า **บทคัดย่อไทยพอดี 1 หน้า (`ก`)** และ **Abstract อังกฤษพอดี 1 หน้า (`ข`)**
    5. **สารบัญ สารบัญตาราง และสารบัญภาพตามคู่มือ มบส. และตัวอย่าง `Mrs.` (`bsru-thesis.cls`):** จัดหัวเรื่องกึ่งกลาง (`สารบัญ` หน้า `ง–จ`, `สารบัญตาราง` หน้า `ฉ`, `สารบัญภาพ` หน้า `ช`) มีหัวกลุ่ม `บทที่` ย่อหน้าเลข `1–5` และ `ภาคผนวก` ย่อหน้า `ก–ฉ` พร้อมหัวต่อหน้า `(ต่อ)`
    6. **เพิ่มภาคผนวก ฉ ผลการสอบภาษาอังกฤษ (`latex/appendices/appendix_f.tex`):** แสดงในสารบัญและตัวเล่มที่ **หน้า 76 (หน้าคั่น)** และ **หน้า 77 (หน้าว่างกรอบเส้นประสำหรับแนบเอกสารรับรองผลสอบ)** โดยยังไม่เพิ่มเอกสารตอบรับบทความตามคำสั่งผู้วิจัย
    7. **ตัดส่วนหัวและข้อความร่างในบทที่ 1 และ 3:** ตัดกล่องข้อมูลร่าง (`ชื่อเรื่องฉบับใช้งาน`, `สถานะ`, `doc/01_authority/...`), ตัด `คำถามการวิจัย`, ตัด `สถานะของบท` ในบทที่ 3 และปรับกาลทั้งเล่มเป็นงานที่ดำเนินการเสร็จสมบูรณ์แล้ว
    8. **ฟอนต์ `TH SarabunPSK` เหมือนกันทั้งเล่ม (`bsru-thesis.cls`, `latex/fonts/`):** ดึงไฟล์ฟอนต์ `THSarabunPSK` แท้ครบ 4 น้ำหนักมาไว้ใน `latex/fonts/` ตั้งค่า serif/sans/mono และสัญลักษณ์สถิติ (`\xbar`, *SD*, *Mdn*, *IQR*, *N*) เป็นชุดเดียวกันทั้งหมด และตัด `\texttt{...}` ออกทั้งเล่ม
    9. **รายการเลขข้อชิดซ้ายและห้ามใช้จุด (`•`):** ตั้งค่า `enumitem` (`wide=\parindent, leftmargin=0pt`) ให้บรรทัดที่ขึ้นใหม่ชิดซ้าย และแปลงรายการจุดทั้งหมดในทุกบท/ภาคผนวก/ประวัติผู้วิจัยเป็นเลขข้อหรือตารางไร้เส้น
    10. **นิยามศัพท์เฉพาะภาษาไทย (`chapters/chapter1.tex`):** ปรับนิยามศัพท์เฉพาะทั้ง 10 ข้อให้ขึ้นต้นเป็นภาษาไทยทั้งหมด (กำกับภาษาอังกฤษในวงเล็บ)
    11. **ตัดสรุปท้ายบททุกบท:** ลบหัวข้อ `สรุปบท` และ `สรุปผลในบทที่ 4` ออกจากทุกบทตามข้อกำหนด
    12. **ใส่เลขตารางกำกับตารางสังเคราะห์ในบทที่ 2 และตารางทั้งเล่ม:** กำกับ **`ตารางที่ 2.1`** การสังเคราะห์เอกสารและงานวิจัยที่เกี่ยวข้อง (หน้า 21–22, พร้อมหัวต่อ `ตารางที่ 2.1 (ต่อ)`) และเลขตารางครบทั้งเล่มในสารบัญตาราง (`2.1`, `3.1–3.3`, `4.1–4.6`, `5.1`)
    13. **ตัดกรอบแนวคิดการวิจัยซ้ำซ้อนในบทที่ 2 (`chapters/chapter2.tex`):** ลบหัวข้อกรอบแนวคิดการวิจัยในบทที่ 2 และข้อ 10 ออกจากรายการนำบท คงไว้เฉพาะบทที่ 1 (`ภาพที่ 1.1` หน้า 8)
    14. **แผนภาพบทที่ 3 (และบทที่ 1, 4) คมชัด (`latex/figures/src/`):** สร้างแผนภาพเวกเตอร์ใหม่ด้วย XeLaTeX/TikZ + `TH SarabunPSK` ขนาดใหญ่อ่านชัดเจน 300 DPI ครบ 5 ภาพ (`fig_1_1`, `fig_3_1`, `fig_3_2`, `fig_3_3`, `fig_4_1`)
    15. **บทที่ 4 และ 5 ตามวัตถุประสงค์ 3 ข้อและตรงตามบทความวิจัยที่ส่งไปแล้ว 100% (`chapters/chapter4.tex`, `chapters/chapter5.tex`):** ปรับโครงสร้างตาม `Mrs.` และ `research_article_10pages.tex` (ตารางสัญลักษณ์ไร้เส้น + การนำเสนอผล + ตอนที่ 1–3, `ตารางที่ 4.1–4.6`, แก้ความกว้างคอลัมน์ `ตารางที่ 4.2` ไม่ให้ล้นขอบล่าง, และบทที่ 5 `ตารางที่ 5.1` + สรุป/อภิปราย/ข้อเสนอแนะ 3 ข้อ) ยึดตัวเลขชุดเดียวกับบทความทั้งหมด (`N = 20`, นวัตกรรม $\bar{X} = 4.69, SD = 0.45$, `IOC = 0.67–1.00` เฉลี่ย `0.93`, ความยากง่าย `0.45–0.70`, อำนาจจำแนก `0.35–0.60`, `KR-20 = 0.84`, `CVI = 1.00`, $\kappa_w = 0.88$, ระบบ 61/61 และ 9/9 ผ่าน 100%, 20 เซสชันรั่วไหล 0, ผู้เรียนเสมือน 3 กลุ่ม Novice 1.70→4.70 / Inter 6.70→11.70 / Adv 11.30→15.30, คะแนน `Mdn` 6.5 → 10.0 → 13.5 → 15.0 [85.0%], Transfer 14.5 [80.0%], Wilcoxon `Z = -3.92, p < .001`)
    16. **บรรณานุกรม APA 7th ภาษาไทยมาก่อนภาษาอังกฤษ (`latex/references_formatted.tex`):** เรียงภาษาไทย 5 รายการ (ก–ฮ, ใช้ `และ`) มาก่อนภาษาอังกฤษ 27 รายการ (A–Z) ไม่มีวงเล็บ `[Author, Year]` ย่อหน้าแขวน 36bp จัดชิดซ้าย (`\raggedright` + `\XeTeXlinebreaklocale "en"` สำหรับส่วนอังกฤษ) ปราศจากช่องว่างยืดใน DOI/URL
  - **การสร้างเอกสารส่งต่องาน (`CURRENT_HANDOFF.md`) และอัปเดต `AGENTS.md`:** บันทึกสถานะ Release v2.0, รายละเอียดการแก้ครบ 16 ประเด็น, รายการจุดเว้นว่างรอเติม (`ประธานกรรมการ`, `กรรมการผู้ทรงคุณวุฒิ`, ใบรับรองผลสอบภาษาอังกฤษหน้า 77) และคำสั่ง Build ไว้ครบถ้วน
- **15 ธันวาคม 2569 (แก้ไขปัญหาช่องไฟภาษาไทยห่าง/ตัดคำไม่สวยทั้งเล่ม และปรับชื่อคณบดีบัณฑิตวิทยาลัย):**
  1. **แก้บั๊กช่องไฟฟอนต์ `THSarabunPSK` (`latex/bsru-thesis.cls`):** พบว่า `\setmonofont` ที่โหลดไฟล์ฟอนต์เดียวกับ `\setmainfont` ไปตั้งค่า `WordSpace={1,0,0}` ทำให้ `\fontdimen3` (ความยืดช่องว่าง) ของฟอนต์เนื้อหาหลักทั้งเล่มกลายเป็น `0pt` ส่งผลให้ XeLaTeX ต้องยืดช่องว่างภายในคำไทยแทน แก้ไขโดยกำหนด `WordSpace={1,1.2,0.8}` ให้ฟอนต์หลัก/sans และ `WordSpace={1,1.0,0.6}` ให้ mono พร้อมตั้ง `\XeTeXlinebreakskip = 0pt`, `\tolerance=800`, `\emergencystretch=1.5em` และถอด `\sloppy` ออกจากบทคัดย่อ ผลลัพธ์คือข้อความไทยและอังกฤษจัดชิดขอบซ้าย-ขวาได้สม่ำเสมอทั้งเล่มโดยไม่มีคำไทยแตกห่าง (`ขอกราบ`, `รูบริก`, `สาขาวิชาคอมพิวเตอร์ศึกษา`) และคงจำนวน 89 หน้า (บทคัดย่อไทย `ก` / อังกฤษ `ข` พอดีหน้าละ 1 หน้า)
  2. **ปรับชื่อคณบดีบัณฑิตวิทยาลัย (`latex/metadata.tex`):** ปรับเป็น **`ผศ.ดร.นุกูล สาระวงศ์`** ตามที่ผู้วิจัยระบุและคอมไพล์ PDF ใหม่ครบ 3 รอบเรียบร้อย




