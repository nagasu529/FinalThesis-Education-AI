# รายงานการจัดระเบียบแฟ้มข้อมูลและปรับปรุง Router (Reorganization Report)

**โครงการ:** AI Persona Classroom Research  
**วันที่ดำเนินการ:** 25 ตุลาคม 2569  
**ผู้ดำเนินการ:** Implementation Subagent  
**ขอบเขต:** จัดระเบียบแฟ้มข้อมูลใน `doc/` ทั้งหมด และปรับปรุง root `agent.md` สู่ Canonical Entry Router (ไม่มีการทำ Milestone M1/M2 หรือเขียนโค้ด `ai_persona_agent` ในรอบนี้)

---

## 1. บทสรุปการดำเนินงาน (Executive Summary)

- ได้จัดหมวดหมู่แฟ้มข้อมูลเดิมทั้งหมด **36 รายการ** จากโฟลเดอร์ `doc/` เข้าสู่ 7 หมวดหมู่หลัก และ 1 คลังเก็บประวัติ (`90_archive/`) ตามโครงสร้างเป้าหมายที่กำหนดอย่างเคร่งครัด
- **ไม่มีไฟล์สูญหาย (0 file lost):** แฟ้มข้อมูลเดิมครบ 36 รายการ โดยแบ่งเป็น Current Active 19 รายการ และ Superseded Archive 17 รายการ
- **ไม่มีการลบ ไม่มีการ Publish ไม่มีการ Push และไม่มีการสร้าง Remote Repository**
- **ความสมบูรณ์ระดับไบนารี (Byte-Identical Preservation):**
  - Locked Master Baseline v1.0 คงค่า SHA-256 เป็น `3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965` ตรงกัน 100%
  - เอกสารต้นฉบับไบนารีทั้ง 13 แฟ้ม (.pdf และ .docx) มีค่าแฮช SHA-256 ตรงกันทุกไบต์ทั้งก่อนและหลังการย้าย
- ปรับปรุง root `agent.md` ให้เป็น Canonical Entry Router ที่กระชับ ทนทาน และครอบคลุมกฎเกณฑ์ทั้งหมด
- สร้าง root `AGENTS.md` แบบสั้นเพื่อเป็นพอยน์เตอร์ชี้ให้ Agent ทุกตัวอ่าน `agent.md` โดยไม่ทำ Duplicate Rules
- สร้าง `doc/README.md` เป็นสารบัญกลางแสดง Current Authority, Current Working Files และประวัติแฟ้มข้อมูล
- อัปเดตลิงก์เส้นทาง (Path References) ใน Active Markdown ทั้งหมดให้ตรงกับที่ตั้งใหม่ โดยไม่กระทบระเบียบวิธีวิจัยหรือสาระวิชาการ

---

## 2. ตารางผังการย้ายแฟ้มข้อมูล (Before / After Mapping)

| # | แฟ้มข้อมูลเดิม (Before) | แฟ้มข้อมูลใหม่ (After) | หมวดหมู่ | สถานะ |
|:---:|---|---|---|:---:|
| 1 | `doc/00_STATUS_GAPS_AND_DECISIONS_v0.4.md` | `doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md` | Project Control | **Active** |
| 2 | `doc/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md` | `doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md` | Authority | **Active (Locked)** |
| 3 | `doc/04_RESEARCH_DESIGN_LOCK_v1.3.md` | `doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md` | Authority | **Active (Locked)** |
| 4 | `doc/01_CHAPTER_1_DRAFT_v0.2.md` | `doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md` | Chapters | **Active** |
| 5 | `doc/02_CHAPTER_2_DRAFT_v0.2.md` | `doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md` | Chapters | **Active** |
| 6 | `doc/03_CHAPTER_3_DRAFT_v0.3.md` | `doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md` | Chapters | **Active** |
| 7 | `doc/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx` | `doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx` | Chapters | **Active** |
| 8 | `doc/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf` | `doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf` | Chapters | **Active** |
| 9 | `doc/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md` | `doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md` | Instruments | **Active** |
| 10 | `doc/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md` | `doc/03_instruments/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md` | Instruments | **Active** |
| 11 | `doc/EXPERT_VALIDATION_PACKAGE_v0.1.docx` | `doc/03_instruments/EXPERT_VALIDATION_PACKAGE_v0.1.docx` | Instruments | **Active** |
| 12 | `doc/EXPERT_VALIDATION_PACKAGE_PREVIEW_v0.1.pdf` | `doc/03_instruments/EXPERT_VALIDATION_PACKAGE_PREVIEW_v0.1.pdf` | Instruments | **Active** |
| 13 | `doc/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md` | `doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md` | Agent System | **Active** |
| 14 | `doc/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md` | `doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md` | Agent System | **Active** |
| 15 | `doc/คู่มือสารนิพนธ์.pdf` | `doc/05_sources/คู่มือสารนิพนธ์.pdf` | Sources | **Active (Source)** |
| 16 | `doc/รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf` | `doc/05_sources/รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf` | Sources | **Active (Confidential Source)** |
| 17 | `doc/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx` | `doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx` | Sources | **Active (Source)** |
| 18 | `doc/AI_Persona_Classroom_Research_Presentation_Draft.docx` | `doc/05_sources/AI_Persona_Classroom_Research_Presentation_Draft.docx` | Sources | **Active (Source Artifact)** |
| 19 | `doc/AI_Persona_Infographic_4pages_corrected.pdf` | `doc/05_sources/AI_Persona_Infographic_4pages_corrected.pdf` | Sources | **Active (Source Artifact)** |
| 20 | `doc/00_STATUS_GAPS_AND_DECISIONS.md` | `doc/90_archive/00_project_control/00_STATUS_GAPS_AND_DECISIONS.md` | Archive | Archived |
| 21 | `doc/00_STATUS_GAPS_AND_DECISIONS_v0.2.md` | `doc/90_archive/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.2.md` | Archive | Archived |
| 22 | `doc/00_STATUS_GAPS_AND_DECISIONS_v0.3.md` | `doc/90_archive/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.3.md` | Archive | Archived |
| 23 | `doc/04_RESEARCH_DESIGN_LOCK_v1.1.md` | `doc/90_archive/01_authority/04_RESEARCH_DESIGN_LOCK_v1.1.md` | Archive | Archived |
| 24 | `doc/04_RESEARCH_DESIGN_LOCK_v1.2.md` | `doc/90_archive/01_authority/04_RESEARCH_DESIGN_LOCK_v1.2.md` | Archive | Archived |
| 25 | `doc/01_CHAPTER_1_DRAFT_v0.1.md` | `doc/90_archive/02_chapters/01_CHAPTER_1_DRAFT_v0.1.md` | Archive | Archived |
| 26 | `doc/02_CHAPTER_2_DRAFT_v0.1.md` | `doc/90_archive/02_chapters/02_CHAPTER_2_DRAFT_v0.1.md` | Archive | Archived |
| 27 | `doc/02_CHAPTER_2_OUTLINE_AND_REVIEW_MATRIX_v0.1.md` | `doc/90_archive/02_chapters/02_CHAPTER_2_OUTLINE_AND_REVIEW_MATRIX_v0.1.md` | Archive | Archived |
| 28 | `doc/03_CHAPTER_3_DEPENDENCY_CHECKLIST.md` | `doc/90_archive/02_chapters/03_CHAPTER_3_DEPENDENCY_CHECKLIST.md` | Archive | Archived |
| 29 | `doc/03_CHAPTER_3_DRAFT_v0.1.md` | `doc/90_archive/02_chapters/03_CHAPTER_3_DRAFT_v0.1.md` | Archive | Archived |
| 30 | `doc/03_CHAPTER_3_DRAFT_v0.2.md` | `doc/90_archive/02_chapters/03_CHAPTER_3_DRAFT_v0.2.md` | Archive | Archived |
| 31 | `doc/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.1.docx` | `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.1.docx` | Archive | Archived |
| 32 | `doc/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.2.docx` | `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.2.docx` | Archive | Archived |
| 33 | `doc/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.1.pdf` | `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.1.pdf` | Archive | Archived |
| 34 | `doc/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.2.pdf` | `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.2.pdf` | Archive | Archived |
| 35 | `doc/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.1.md` | `doc/90_archive/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.1.md` | Archive | Archived |
| 36 | `doc/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.2.md` | `doc/90_archive/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.2.md` | Archive | Archived |

---

## 3. การตัดสินใจจัดหมวดหมู่เฉพาะกรณี (Categorization Rulings)

ตามข้อกำหนดข้อ 8 ("หากพบไฟล์จัดหมวดไม่ได้ ให้เลือกหมวดที่ใกล้สุดและบันทึก ruling ใน report ห้ามถามกลับ"):

1. **`02_CHAPTER_2_OUTLINE_AND_REVIEW_MATRIX_v0.1.md`:**  
   - *คำวินิจฉัย:* ย้ายไปที่ `doc/90_archive/02_chapters/`  
   - *เหตุผล:* เอกสารนี้เป็นโครงร่างและเมทริกซ์การทบทวนวรรณกรรมเบื้องต้นสำหรับบทที่ 2 ซึ่งถูกแทนที่อย่างสมบูรณ์แล้วโดย `02_CHAPTER_2_DRAFT_v0.2.md` จึงจัดเป็นเอกสารประวัติของหมวดบทวิจัย
2. **`03_CHAPTER_3_DEPENDENCY_CHECKLIST.md`:**  
   - *คำวินิจฉัย:* ย้ายไปที่ `doc/90_archive/02_chapters/`  
   - *เหตุผล:* เอกสารนี้เป็นเกตตรวจสอบเงื่อนไขก่อนการร่างบทที่ 3 ซึ่งปัจจุบันบทที่ 3 ได้ถูกร่างจนถึงฉบับ v0.3 และระเบียบวิธีวิจัยได้ล็อกใน Design Lock v1.3 เรียบร้อยแล้ว จึงจัดเป็นเอกสารประวัติของหมวดบทวิจัย
3. **`AI_Persona_Classroom_Research_Presentation_Draft.docx` และ `AI_Persona_Infographic_4pages_corrected.pdf`:**  
   - *คำวินิจฉัย:* ย้ายไปที่ `doc/05_sources/`  
   - *เหตุผล:* เอกสารทั้งสองเป็นเอกสารประกอบแนวคิด (Presentation & Infographic) ซึ่งไม่ใช่บทวิจัยหรือแบบเครื่องมือวิจัยหลัก แต่เป็นแหล่งข้อมูลอ้างอิงเบื้องต้นของโครงการ จึงจัดเป็น Supporting Source Artifacts ภายใต้หมวด `05_sources/` ตามข้อกำหนดลำดับอำนาจเอกสาร

---

## 4. บันทึกค่าตรวจสอบความถูกต้อง (SHA-256 Checksums Before and After)

ค่า SHA-256 ของแฟ้มข้อมูลเดิมทั้ง 36 รายการ ก่อนและหลังการจัดโครงสร้าง:

| แฟ้มข้อมูล (ปลายทาง) | SHA-256 ก่อนย้าย | SHA-256 หลังย้าย | ผลการตรวจ |
|---|---|---|:---:|
| `doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md` | `fa81227023f5de54a7216882d5ab936911123fd9aa20e271b022c4e2c4bd2f8e` | `0c65a5baf586c95b1d35df5c5e1e9caa0cfaaa4551762ea7bbd44a09c4857c14` | Intentionally Updated |
| `doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md` | `3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965` | `3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965` | **MATCH (Locked)** |
| `doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md` | `bc46235d313ba3e9b04056eab6a2992746fc66d032c55b4fd4666875c3e94a45` | `bc46235d313ba3e9b04056eab6a2992746fc66d032c55b4fd4666875c3e94a45` | **MATCH (Locked)** |
| `doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md` | `6789fbee8bbda12cb965b35d9d34250fbe58a8390701ebe42057c62a46fc71fe` | `948ae002def808b86ece110803bf597e687774a0e19dc2b85995a9e180c9ddee` | Intentionally Updated |
| `doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md` | `7e0ae44017d130bdef15de0a1bad496cb98789da8c64a398c2e47f40aaa54976` | `7e0ae44017d130bdef15de0a1bad496cb98789da8c64a398c2e47f40aaa54976` | **MATCH** |
| `doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md` | `4b9655af51226267c782edf3b50e83a26305b66e1438577d23d769aab1eb6915` | `4b9655af51226267c782edf3b50e83a26305b66e1438577d23d769aab1eb6915` | **MATCH** |
| `doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx` | `515c781e78861835f3d4148e3c7c1658fd0e7788d22dc0b2f0b5ccd1a45828df` | `515c781e78861835f3d4148e3c7c1658fd0e7788d22dc0b2f0b5ccd1a45828df` | **MATCH (Binary)** |
| `doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.3.pdf` | `3202c401bd5335434c8f9543e42123bfaa872ed6902769027e7fa0e81c9ae53f` | `3202c401bd5335434c8f9543e42123bfaa872ed6902769027e7fa0e81c9ae53f` | **MATCH (Binary)** |
| `doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md` | `02ebf799c6c6adc86390b7544155c1845804a431b5a1d35321fb7a6f634c9df8` | `59d420c0f47dc82e24cacd6c935e3b70866d520ab815c49c0a30301dcb640273` | Intentionally Updated |
| `doc/03_instruments/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md` | `726572ed38cace83e2571854f106d45747b3e4b07eb4c9e40b061717d9a79b28` | `726572ed38cace83e2571854f106d45747b3e4b07eb4c9e40b061717d9a79b28` | **MATCH** |
| `doc/03_instruments/EXPERT_VALIDATION_PACKAGE_v0.1.docx` | `9be550b61b8d4e95916a42f7aaad8a1140dd0ade3aadef4da5575cf1a5d0dba2` | `9be550b61b8d4e95916a42f7aaad8a1140dd0ade3aadef4da5575cf1a5d0dba2` | **MATCH (Binary)** |
| `doc/03_instruments/EXPERT_VALIDATION_PACKAGE_PREVIEW_v0.1.pdf` | `6350b2a60f0039212f4cf4bca0a9d4df703a98613a7246cc94134378a6f81edf` | `6350b2a60f0039212f4cf4bca0a9d4df703a98613a7246cc94134378a6f81edf` | **MATCH (Binary)** |
| `doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md` | `166818759fe3c9f59c4cb380445d2b12d1c3d46729fb9aa23ed8982b52f28fb0` | `73f0a92cbbe22963623df20ad6b73b9c887d913478ee75ed41dd07367655520a` | Intentionally Updated |
| `doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md` | `f29f7c5db7077c82e8dab10ed826167ae91817e25d77f0b62f7235938e06e46d` | `8042a4b436a833a6925d5adb9d0976d9399e7a81f0042520d95cb9fded8e00d4` | Intentionally Updated |
| `doc/05_sources/คู่มือสารนิพนธ์.pdf` | `cb74156c0ee2d11ee3f294aa55244ed557bab9e8e6d21aae9b2220cdaf70a847` | `cb74156c0ee2d11ee3f294aa55244ed557bab9e8e6d21aae9b2220cdaf70a847` | **MATCH (Binary)** |
| `doc/05_sources/รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf` | `41d61ba1d533213b70d2977a9fb9d77fe6be87510e8587ea5abc05a79f05a927` | `41d61ba1d533213b70d2977a9fb9d77fe6be87510e8587ea5abc05a79f05a927` | **MATCH (Binary)** |
| `doc/05_sources/มคอ3_1_69_ED28203-ฮาร์ดแวร์คอมพิวเตอร์.docx` | `848d12b07c13885b59be1828ee0f7d66c2a917c0d99adc7f0fed706102746f85` | `848d12b07c13885b59be1828ee0f7d66c2a917c0d99adc7f0fed706102746f85` | **MATCH (Binary)** |
| `doc/05_sources/AI_Persona_Classroom_Research_Presentation_Draft.docx` | `7384dd1eefa13b918a9ca2c28d082c7c31358350fca58471d82981bb3f54242e` | `7384dd1eefa13b918a9ca2c28d082c7c31358350fca58471d82981bb3f54242e` | **MATCH (Binary)** |
| `doc/05_sources/AI_Persona_Infographic_4pages_corrected.pdf` | `fcb101da9b9c0d8c55677b668925a7aa6ad9db555cb7540bf687ae5355e483ac` | `fcb101da9b9c0d8c55677b668925a7aa6ad9db555cb7540bf687ae5355e483ac` | **MATCH (Binary)** |
| `doc/90_archive/00_project_control/00_STATUS_GAPS_AND_DECISIONS.md` | `fb4d0a1e2b3107bc851740499d0bb82d9e078dd5d1bb16110180016059a32ca3` | `fb4d0a1e2b3107bc851740499d0bb82d9e078dd5d1bb16110180016059a32ca3` | **MATCH** |
| `doc/90_archive/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.2.md` | `ba84c2a24d91be0ad80320d78cca0acfc55d14bf553a0ec71231c57ff5926b6c` | `ba84c2a24d91be0ad80320d78cca0acfc55d14bf553a0ec71231c57ff5926b6c` | **MATCH** |
| `doc/90_archive/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.3.md` | `fc5e774ac8f2d7ce666c3f1d9ab98fdbc6f794fd81804ff1f55cbbd70358468e` | `fc5e774ac8f2d7ce666c3f1d9ab98fdbc6f794fd81804ff1f55cbbd70358468e` | **MATCH** |
| `doc/90_archive/01_authority/04_RESEARCH_DESIGN_LOCK_v1.1.md` | `88b43e18ca98f0984a56983016b7400db45f6eac18bd7cff919b2affc5ced8c4` | `88b43e18ca98f0984a56983016b7400db45f6eac18bd7cff919b2affc5ced8c4` | **MATCH** |
| `doc/90_archive/01_authority/04_RESEARCH_DESIGN_LOCK_v1.2.md` | `b430da592e14c82e37d23a63865b03e825ffc1fe69782e0301b0765dd1e24248` | `b430da592e14c82e37d23a63865b03e825ffc1fe69782e0301b0765dd1e24248` | **MATCH** |
| `doc/90_archive/02_chapters/01_CHAPTER_1_DRAFT_v0.1.md` | `c99abb45ed86219846c6d9bccf640e623607addd28eac07219793fc475fdd864` | `c99abb45ed86219846c6d9bccf640e623607addd28eac07219793fc475fdd864` | **MATCH** |
| `doc/90_archive/02_chapters/02_CHAPTER_2_DRAFT_v0.1.md` | `afae4e5c767e13e6d24a19f881f3f732f4b983b6052d1a01a72192a998090269` | `afae4e5c767e13e6d24a19f881f3f732f4b983b6052d1a01a72192a998090269` | **MATCH** |
| `doc/90_archive/02_chapters/02_CHAPTER_2_OUTLINE_AND_REVIEW_MATRIX_v0.1.md` | `ab6ae32d3fa2fb446571a5a5b93389e37a5e0ec57a5f9962c45be369d130c9b7` | `ab6ae32d3fa2fb446571a5a5b93389e37a5e0ec57a5f9962c45be369d130c9b7` | **MATCH** |
| `doc/90_archive/02_chapters/03_CHAPTER_3_DEPENDENCY_CHECKLIST.md` | `e4624815b2252466a978605d132660176b79e1cc2ef077c1a3072f9a98a35e12` | `e4624815b2252466a978605d132660176b79e1cc2ef077c1a3072f9a98a35e12` | **MATCH** |
| `doc/90_archive/02_chapters/03_CHAPTER_3_DRAFT_v0.1.md` | `1745215a9799f85be0836d3b94f8a9eb1b940544eeecb32e8a02cd7b839972ac` | `1745215a9799f85be0836d3b94f8a9eb1b940544eeecb32e8a02cd7b839972ac` | **MATCH** |
| `doc/90_archive/02_chapters/03_CHAPTER_3_DRAFT_v0.2.md` | `7c533cc3db7409562d21384f9851bb4ca809bf2b4b9e4a1cbb38c398df401446` | `7c533cc3db7409562d21384f9851bb4ca809bf2b4b9e4a1cbb38c398df401446` | **MATCH** |
| `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.1.docx` | `e9a960bee95034284ef199288a3dd5dbbdb5301c69b8fcfb0bc77b0ad34a5800` | `e9a960bee95034284ef199288a3dd5dbbdb5301c69b8fcfb0bc77b0ad34a5800` | **MATCH (Binary)** |
| `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.2.docx` | `b27ad97c6bed235e47cdb081062bf7d4f3e8b6a93d326b854783ddd870d25e0b` | `b27ad97c6bed235e47cdb081062bf7d4f3e8b6a93d326b854783ddd870d25e0b` | **MATCH (Binary)** |
| `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.1.pdf` | `864f3f605caf570c3785f6cb3d23c17c425f67a95638e535a3ed2ed6b9c71411` | `864f3f605caf570c3785f6cb3d23c17c425f67a95638e535a3ed2ed6b9c71411` | **MATCH (Binary)** |
| `doc/90_archive/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_PREVIEW_v0.2.pdf` | `76baca320c433b82070c5b83519121cd3803db853761897b24de910c58978bd1` | `76baca320c433b82070c5b83519121cd3803db853761897b24de910c58978bd1` | **MATCH (Binary)** |
| `doc/90_archive/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.1.md` | `2d7a1c55e51d38f2a85b47609788897aedc8f14c0ee65cd6a920cd2393d3d511` | `2d7a1c55e51d38f2a85b47609788897aedc8f14c0ee65cd6a920cd2393d3d511` | **MATCH** |
| `doc/90_archive/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.2.md` | `52170161d6d26ad9b69054b303d871e3e855751510237da889e6539870415410` | `52170161d6d26ad9b69054b303d871e3e855751510237da889e6539870415410` | **MATCH** |

---

## 5. การจำแนกประเภทการเปลี่ยนแปลงเนื้อหา (Files Modified vs Preserved)

### 5.1 แฟ้มข้อมูลที่แก้ไขอย่างมีเจตนาเฉพาะจุด (Intentionally Updated - 6 แฟ้ม)
ทุกการแก้ไขจำกัดเฉพาะการปรับปรุง Path References และ Folder Tree ให้สอดคล้องกับที่ตั้งใหม่ ไม่มีการแก้ไขระเบียบวิธีวิจัย วัตถุประสงค์ คำถามวิจัย หรือสาระทางวิชาการใด ๆ:
1. `agent.md`: เรียบเรียงใหม่เป็น Canonical Entry Router ตามข้อกำหนดข้อ 4
2. `doc/00_project_control/00_STATUS_GAPS_AND_DECISIONS_v0.4.md`: อัปเดตการอ้างอิง `04_RESEARCH_DESIGN_LOCK_v1.1.md` สู่ `doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md`
3. `doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md`: อัปเดตการอ้างอิง Design Lock สู่ `doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1.3.md`
4. `doc/03_instruments/05_INSTRUMENT_BLUEPRINT_AND_CALCULATION_TEMPLATES_v0.3.md`: อัปเดตเส้นทางแบบฟอร์มผู้ทรงคุณวุฒิสู่ `doc/03_instruments/06_EXPERT_VALIDATION_PROTOCOL_AND_FORMS_v0.1.md`
5. `doc/04_agent_system/07_AI_AGENT_SYSTEM_DESIGN_v0.1.md`: อัปเดตแผนผังไดเรกทอรี `doc/` ในหัวข้อ 13 ให้มีโฟลเดอร์ `04_agent_system/`
6. `doc/04_agent_system/08_AI_AGENT_IMPLEMENTATION_PLAN_v0.1.md`: อัปเดตเส้นทาง Spec, แผนผังโฟลเดอร์, และรายการไฟล์ใน Task 8/Task 9 สู่โฟลเดอร์ `doc/04_agent_system/` และ `doc/02_chapters/`

### 5.2 แฟ้มข้อมูลที่สร้างขึ้นใหม่ (Newly Created - 3 แฟ้ม)
1. `AGENTS.md` (root): พอยน์เตอร์แบบสั้นชี้ไปยัง `agent.md`
2. `doc/README.md`: ดัชนีสารบัญเอกสารภาพรวม
3. `doc/00_project_control/REORGANIZATION_REPORT.md`: เอกสารรายงานนี้

### 5.3 แฟ้มข้อมูลที่คงสภาพเดิม 100% (Content-Preserved - 31 แฟ้ม)
แฟ้มข้อมูลที่เหลือทั้ง 31 รายการ (รวมถึง Master Baseline v1.0, Design Lock v1.3, เอกสาร PDF/DOCX ทั้งหมด 13 แฟ้ม, และเอกสาร Archive ทั้ง 17 แฟ้ม) ได้รับการคงสภาพทุกอักขระและทุกไบต์

---

## 6. คำสั่งและผลการตรวจสอบ (Verification Commands & Results)

### การตรวจนับจำนวนไฟล์ (File Inventory Verification)
- **คำสั่ง:** `find doc -type f -not -name ".DS_Store" | wc -l`
- **ผลลัพธ์:** 38 แฟ้ม (ประกอบด้วย 36 แฟ้มเดิม + 2 แฟ้มใหม่คือ `doc/README.md` และ `doc/00_project_control/REORGANIZATION_REPORT.md`)
- **การยืนยัน:** ไม่มีไฟล์เดิมสูญหายแม้แต่ไฟล์เดียว

### การตรวจสอบแฮชของ Baseline v1.0
- **คำสั่ง:** `shasum -a 256 doc/01_authority/AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md`
- **ผลลัพธ์:** `3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965`
- **การยืนยัน:** ค่าแฮชตรงกับค่าที่กำหนดไว้ใน Baseline ข้อกำหนดเดิมทุกประการ

### การตรวจสอบแฮชของเอกสารไบนารี (.pdf และ .docx)
- **คำสั่ง:** คำนวณ SHA-256 เทียบระหว่างก่อนย้ายและหลังย้าย
- **ผลลัพธ์:** เอกสารทั้ง 13 รายการมีค่าแฮชตรงกัน 100% ไม่มีความเสียหายจากการย้ายไฟล์

### การตรวจสอบเส้นทางคงค้าง (Broken Path Audit)
- **คำสั่ง:** ตรวจสอบการอ้างอิง `doc/` ใน Active Markdown
- **ผลลัพธ์:** ไม่พบเส้นทางเก่าที่ชี้ผิดตำแหน่ง ลิงก์ทั้งหมดชี้ไปยังโฟลเดอร์ย่อยใหม่ครบถ้วน
