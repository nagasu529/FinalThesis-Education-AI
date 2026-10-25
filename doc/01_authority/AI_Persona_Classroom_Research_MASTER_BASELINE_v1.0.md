# AI Persona Classroom Research — MASTER PROJECT BASELINE

> **Document ID:** `AI-PERSONA-RESEARCH-BASELINE`  
> **Version:** `v1.0`  
> **Updated:** 25 October 2026 (พ.ศ. 2569)  
> **Status:** **CORE RESEARCH DESIGN LOCKED — Ready for Chapter 1–3 drafting**  
> **Project:** วิจัยในชั้นเรียนเพื่อพัฒนาทักษะ Hardware & Network Troubleshooting ด้วย AI Pedagogical Persona  
> **Working method:** `Draft → Review → Refine → Lock → Continue`  
> **Purpose:** เป็นเอกสารกลาง (single working baseline) สำหรับการเขียนรายงานวิจัย 5 บท การออกแบบนวัตกรรม/เครื่องมือ การเก็บข้อมูล และการทำงานต่อระหว่างแชตหรือเครื่องมือ AI  
> **Confidentiality:** ใช้เอกสารตัวอย่างที่ระบุว่า “ห้ามเผยแพร่” เพื่อศึกษาโครงสร้างภายในโครงการเท่านั้น ไม่แจกจ่ายหรือคัดลอกเผยแพร่ต้นฉบับ

---

## 0. วิธีใช้เอกสารนี้และลำดับอำนาจของข้อมูล

1. ใช้ **ไฟล์นี้เป็น baseline ล่าสุดสำหรับการตัดสินใจด้าน Research Design** และใช้เป็นจุดเริ่มต้นในแชตใหม่
2. ใช้ `AI Persona Classroom Research — Project Context.md` เป็น **เอกสารบริบทและประวัติแนวคิด**; ส่วนที่ขัดกับการตัดสินใจล่าสุดในไฟล์นี้ (โดยเฉพาะการทดลองสองกลุ่ม) ให้ใช้ไฟล์นี้เป็นหลัก
3. ใช้ `รายงานวิจัย บทที่ 1-5 ห้ามเผยแพร่ ใช้ในการเรียนการ_261019_182621.pdf` เป็น **แนวทางหลักของโครงสร้างรายงาน 5 บท**
4. ใช้ `คู่มือสารนิพนธ์.pdf` เป็น **คู่มือประกอบ** เรื่องรูปแบบและองค์ประกอบทางวิชาการ; หากรายละเอียดรูปแบบขัดกัน ให้ตรวจยืนยันข้อกำหนดรายวิชา/ผู้ประเมินก่อนเลือก ไม่อนุมานว่าคู่มือระดับบัณฑิตศึกษาบังคับใช้ทุกข้อกับงานรายวิชานี้
5. ใช้ `AI_Persona_Classroom_Research_Presentation_Draft.docx` และ `กิตติ_ฟอร์มข้อมูลการทำวิจัยปฏิบัติการ_แนวทาง_AI_Agent.docx` เป็น **เอกสารประกอบที่มาของปัญหาและแนวคิด** ไม่ใช่รายงานผลการวิจัยที่ทำเสร็จแล้ว
6. **LOCKED** หมายถึงใช้เป็นข้อกำหนดหลักในการร่างและออกแบบต่อ เว้นแต่ผู้วิจัยอนุมัติการเปลี่ยนอย่างชัดแจ้ง; ไม่เท่ากับการอนุมัติผลการวิจัย หรือยืนยันรายละเอียดที่ยังไม่ทำจริง
7. ห้ามสร้างผลสำรวจ คะแนน ค่า IOC/CVI, ค่า p, จำนวนผู้เข้าร่วมจริง, บันทึกภาคสนาม, บทสัมภาษณ์ หรือเอกสารอ้างอิงที่ยังไม่ตรวจสอบ

**Source-of-truth distinction**

- **Facts confirmed in conversation**: บริบทชั้นเรียน, นักศึกษาประมาณ 20 คน, พื้นฐาน Hardware/Network แตกต่างกัน, เลือกใช้ Classroom Action Research
- **Decisions locked for drafting**: งานวิจัย 2 วงจร, กลุ่มชั้นเรียนเดียว, 3 Pedagogical Personas, APT Model, Primary Outcome, วัตถุประสงค์/คำถามวิจัย v1.0
- **Design proposals awaiting operational lock**: รายละเอียดกิจกรรม, ระยะเวลา 6 สัปดาห์, วิธีเลือก Persona, ชุดโจทย์จริง, Rubric scoring, วิธีวิเคราะห์เชิงอนุมาน, ระบบและ AI Provider
- **Not yet available**: ผลการวิจัยจริงจากการดำเนินการและการวิเคราะห์ข้อมูล

---

## 1. Research Identity — Locked / Working

### 1.1 ชื่อเรื่องภาษาไทย — Working Title (ใช้ร่างเล่มได้; ชื่อ Final ยังปรับถ้อยคำได้)

**การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท**

- ประเภทงาน: **Classroom Action Research** / วิจัยปฏิบัติการในชั้นเรียน
- ระดับ: ปริญญาตรี ชั้นปีที่ 2 คณะครุศาสตร์
- เนื้อหา: ฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย; เน้นสถานการณ์แก้ปัญหาเชิงวินิจฉัย
- กลุ่มเป้าหมาย: นักศึกษา **ประมาณ 20 คน ทั้งชั้น**; **จำนวนผู้เข้าร่วมวิจัยจริง** ต้องยืนยันก่อนรายงาน
- ลักษณะกลุ่ม: พื้นฐาน/ประสบการณ์ Hardware และ Network ไม่เท่ากัน
- Unit of change: การปรับปรุงแนวทางจัดการเรียนรู้ในชั้นเรียนจากหลักฐานสองวงจร; การพัฒนาทักษะของผู้เรียน
- ไม่ใช้การแบ่งเป็นกลุ่มทดลอง Generic AI vs Persona AI ในงานรอบนี้

### 1.2 Problem Statement — Locked

ผู้เรียนบางส่วนสามารถจดจำ/อธิบายความรู้พื้นฐานได้ แต่มีข้อจำกัดในการเชื่อมความรู้ทางทฤษฎีไปสู่การวิเคราะห์และแก้ปัญหาฮาร์ดแวร์/เครือข่ายอย่างเป็นระบบ (**Knowledge–Practice Gap**) โดยมักแก้ปัญหาแบบ **Trial & Error** แทนการสังเกตอาการ ตั้งสมมติฐาน ตรวจสอบ ตีความหลักฐาน ตัดสินใจ และยืนยันผล

**เป้าหมายการเปลี่ยนแปลง:** `Trial & Error → Systematic Diagnostic Reasoning`

### 1.3 Scope and non-goals — Locked

**In scope**

- พัฒนาและปรับปรุงการสอนผ่านวงจร Action Research 2 วงจร
- ใช้ตัวช่วย AI ที่มี **บทบาททางการสอน** ต่างกัน
- ส่งเสริมทักษะ **Hardware / Network Troubleshooting**
- เก็บหลักฐานพัฒนาการ **ระหว่าง / หลัง** เรียน และทดสอบการประยุกต์ใช้กับโจทย์ใหม่
- สะท้อนผลปัญหาการใช้ AI กับผู้เรียนที่มีพื้นฐานแตกต่างกัน

**Out of scope for this study**

- การทดสอบเชิงเหตุ-ผลว่า Persona AI **ดีกว่า Generic AI**
- การเปรียบเทียบประสิทธิผลระหว่าง Persona 3 แบบในฐานะกลุ่มทดลองอิสระ
- Adaptive Persona Switching อัตโนมัติเป็น intervention หลัก
- การสร้าง Multi-Agent System ซับซ้อนโดยไม่มีเหตุจำเป็นจากการวิจัย
- การเหมารวมผลของชั้นเรียนขนาดเล็กไปยังประชากรนักศึกษาทั้งหมด

---

## 2. Objectives and Research Questions — Locked for drafting (v1.0)

### 2.1 Research Objectives

**O1.** เพื่อพัฒนาและปรับปรุงแนวทางการจัดการเรียนรู้โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท สำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย ผ่านกระบวนการวิจัยปฏิบัติการในชั้นเรียน

**O2.** เพื่อศึกษาพัฒนาการด้านทักษะการวิเคราะห์และแก้ปัญหาของนักศึกษาระหว่างและหลังการจัดการเรียนรู้ รวมถึงความสามารถในการนำทักษะไปประยุกต์ใช้กับสถานการณ์ใหม่

**O3.** เพื่อศึกษาปัญหา ข้อค้นพบ และแนวทางปรับปรุงการช่วยเหลือผู้เรียนที่มีพื้นฐานแตกต่างกันจากการใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท

### 2.2 Research Questions

**RQ1.** แนวทางการจัดการเรียนรู้โดยใช้ AI แบบกำหนดบทบาทได้รับการพัฒนาและปรับปรุงอย่างไรผ่านกระบวนการวิจัยปฏิบัติการในชั้นเรียน

**RQ2.** นักศึกษามีพัฒนาการด้านทักษะการวิเคราะห์และแก้ปัญหาอย่างไรระหว่างและหลังการจัดการเรียนรู้ และสามารถประยุกต์ใช้ทักษะกับสถานการณ์ใหม่ได้เพียงใด

**RQ3.** การใช้ AI แบบกำหนดบทบาทพบปัญหาและข้อค้นพบเกี่ยวกับการช่วยเหลือผู้เรียนที่มีพื้นฐานแตกต่างกันอย่างไร และควรปรับปรุงแนวทางการจัดการเรียนรู้อย่างไร

### 2.3 Objective → Evidence → Chapter traceability

| Objective / RQ | สิ่งที่ต้องแสดง | หลักฐานหลักที่ต้องจัดทำ | รายงานผลในบทที่ 4 |
|---|---|---|---|
| O1 / RQ1 | การสร้างและปรับปรุงแนวทาง | แผน Cycle 1, observation/reflection notes, บันทึกเหตุผลและรายการแก้ไข, แผน Cycle 2 | ผลการพัฒนาและปรับปรุงกิจกรรม/การใช้ Persona |
| O2 / RQ2 | พัฒนาการและการถ่ายโอนทักษะ | Baseline Task, Performance Tasks ที่เทียบเคียงได้, Rubric, Final Assessment, Transfer Task | คะแนน/รูปแบบพัฒนาการรายบุคคลและภาพรวม + การประยุกต์ใช้ |
| O3 / RQ3 | ปัญหาและข้อค้นพบเชิงการสอน | Field Notes, ผลงานผู้เรียน, Reflection Notes, AI Interaction Log (เมื่อระบบและความยินยอมรองรับ) | ปัญหา/ความต้องการความช่วยเหลือ/ข้อเสนอปรับปรุง |

**Rule:** บทที่ 1 (วัตถุประสงค์) → บทที่ 3 (เครื่องมือ/วิธีเก็บข้อมูล) → บทที่ 4 (ผล) → บทที่ 5 (สรุป/อภิปรายผล) ต้องตอบกันครบทุกข้อ ห้ามเพิ่มวัตถุประสงค์ที่ไม่มีหลักฐานรองรับ

---

## 3. Theoretical and Pedagogical Foundation — Locked

แนวคิดหลักต้องเชื่อมถึง intervention และพฤติกรรมที่สังเกต/วัดได้:

| แนวคิด | หลักการที่ใช้ในงาน | กลไกสังเกตได้ |
|---|---|---|
| **Scaffolding** | ให้ความช่วยเหลือที่เหมาะกับความเข้าใจ/อุปสรรค | คำอธิบาย, Hint, feedback, การลด/เพิ่มระดับการช่วยเหลือ |
| **Socratic Questioning** | ถามนำเพื่อให้ผู้เรียนสร้างเหตุผลเอง | สมมติฐานและคำอธิบายจากผู้เรียนก่อนเฉลย |
| **Problem-Solving / Diagnostic Reasoning** | ใช้กระบวนการแก้ปัญหาที่อาศัยหลักฐาน | ลำดับ Observe → Hypothesis → Test → Evidence → Decision → Verify |
| **Personalized / Adaptive Support** | ผู้เรียนพื้นฐานต่างกันอาจต้องการความช่วยเหลือต่างกัน | ใช้บทบาทช่วยเหลือที่ต่างกันตามความต้องการโดยมีกติกาตรวจสอบได้ |
| **Classroom Action Research** | ปรับวิธีสอนจากหลักฐานจริง | หลักฐาน Cycle 1 → Reflection → เหตุผลปรับ Cycle 2 |

**Important:** ห้ามตีความ Persona เป็นเพียง character, mood, tone หรือชื่อ chatbot; ทุก Persona ต้องต่างกันใน **pedagogical strategy / policy** และนำไปประเมินพฤติกรรมได้

### 3.1 Diagnostic Reasoning Process — Locked

`Observe → Hypothesis → Test → Evidence → Decision → Verify`

1. สังเกตและระบุอาการ
2. ตั้งสมมติฐานเกี่ยวกับสาเหตุ
3. เลือกและดำเนินการตรวจสอบอย่างมีเหตุผล
4. ตีความหลักฐานที่พบ
5. เลือกแนวทางแก้ไข/ตัดสินใจ
6. ตรวจสอบยืนยันผลลัพธ์

### 3.2 Pedagogical Personas — Locked at concept level

| Persona | เป้าหมาย | Pattern | Expected behavior |
|---|---|---|---|
| **Foundation Tutor** | ผู้เรียนยังไม่เข้าใจพื้นฐาน/Concept | `Explain → Example → Check` | อธิบายทีละส่วน ยกตัวอย่าง ตรวจความเข้าใจ |
| **Technician** | รู้ทฤษฎีแต่ไม่รู้ขั้นตอนตรวจสอบและปฏิบัติ | `Observe → Check → Test → Verify` | เน้นอาการ ขั้นตอน เครื่องมือ ผลตรวจ และการยืนยัน |
| **Troubleshooting Coach** | ขาดเหตุผลเชิงวินิจฉัย/เดาสุ่ม | `Hypothesis → Evidence → Question → Decision` | ถามนำ ไม่บอก Root Cause ทันที ให้ผู้เรียนใช้หลักฐานรองรับ |

**Shared learning outcome:** ทุก Persona ต้องนำไปสู่ทักษะ Troubleshooting / Diagnostic Reasoning เดียวกัน; Persona ไม่ใช่ตัวแปรตาม

**Operational rules not yet locked:** วิธีเลือก/กำหนด Persona, เงื่อนไขเปลี่ยน Persona, response/hint/feedback/answer-revealing policy, fallback, versioning, log schema, LLM/provider, knowledge base

### 3.3 APT Troubleshooting Model — Locked at model level

- **A — Assess:** ประเมินพื้นฐาน/ความเข้าใจปัญหา/ความสามารถเริ่มต้น
- **P — Persona-guided Problem Solving:** ฝึกโจทย์ Hardware หรือ Network โดยได้รับ scaffolding ตามบทบาททางการสอน
- **T — Transfer & Test:** ให้ผู้เรียนแก้โจทย์ใหม่ ไม่ใช่โจทย์ที่เพิ่งฝึก เพื่อประเมินการใช้วิธีคิดกับสถานการณ์ใหม่

**Distinction:**

- `Action Research (Plan → Act → Observe → Reflect)` = **methodology ของผู้วิจัย/ผู้สอน**
- `APT (Assess → Persona-guided Problem Solving → Transfer & Test)` = **learning intervention / activity structure สำหรับผู้เรียน**
- `Mission-based Learning` = **learning-experience layer** (ถ้าใช้); **ไม่ใช่ Persona ที่ 4**

---

## 4. Action Research Design — Locked core, operational details pending

### 4.1 Overall Design — Locked

**Whole-class, two-cycle Classroom Action Research** กับผู้เรียนประมาณ 20 คนในบริบทจริง โดยไม่มีการแบ่งกลุ่ม Generic AI vs Persona AI

```text
Identify Classroom Problem
  ↓
Baseline Assessment (prior knowledge + baseline troubleshooting)
  ↓
CYCLE 1: Plan → Act → Observe → Reflect
  ↓
Reflection Gate: findings → justified revision plan
  ↓
CYCLE 2: Re-plan → Act → Observe → Reflect
  ↓
Final Performance Assessment + Transfer Task
  ↓
Synthesis: learning development + practical improvement + limitations
```

### 4.2 What each cycle must contain

| Action Research step | Minimum evidence / artifact |
|---|---|
| **Plan** | เป้าหมายรายวงจร, เนื้อหา/โจทย์, วิธีใช้ Persona, เครื่องมือวัดและบันทึก |
| **Act** | บันทึกกิจกรรมที่ดำเนินการจริง, ตัวอย่างงานนักศึกษา, บันทึกปัญหา/การใช้ AI |
| **Observe** | Performance Rubric, field notes, process evidence, AI logs หากรองรับ |
| **Reflect** | ข้อค้นพบ, หลักฐานที่รองรับ, ข้อจำกัด, สิ่งที่ควรคงไว้/ปรับ, เหตุผล |

**Reflection Gate (mandatory):** ห้ามอธิบาย Cycle 2 ว่าเป็นการ “ปรับปรุง” ถ้าไม่มีหลักฐาน Cycle 1 ที่ระบุชัดว่า **อะไรเปลี่ยน / เพราะอะไร / ส่งผลต่อกิจกรรมหรือเครื่องมืออย่างไร**

### 4.3 Tentative schedule — NOT LOCKED

| ช่วงเวลาเบื้องต้น | งาน | ผลที่ต้องได้ |
|---|---|---|
| สัปดาห์ 1 | Baseline Assessment | baseline knowledge / troubleshooting evidence |
| สัปดาห์ 2–3 | Cycle 1 | plan, learner work, observations, reflection |
| หลัง Cycle 1 | Reflection Gate | revised plan with evidence-linked changes |
| สัปดาห์ 4–5 | Cycle 2 | revised teaching, observations, reflection |
| สัปดาห์ 6 | Final Assessment + Transfer Task | final performance and new-situation evidence |

**หมายเหตุ:** ช่วงดำเนินงานประมาณ 4–6 สัปดาห์และตาราง 6 สัปดาห์ข้างต้นเป็นข้อเสนอ ยังไม่ยืนยันช่วงเวลา/ภาคเรียนจริง

### 4.4 Comparability / interpretive safeguards

- โจทย์วัดทักษะก่อน/ระหว่าง/หลังต้องออกแบบให้ **มีเกณฑ์และระดับความยากเทียบเคียงกัน**; โจทย์ที่ยากขึ้นไม่ได้แปลว่าผู้เรียนถดถอย
- แยก **งานฝึกที่ AI ช่วย** ออกจาก **งานประเมินทักษะอิสระที่ผู้เรียนทำเอง**
- ในการประเมิน Primary Outcome ควรให้ผู้เรียนอธิบายกระบวนการแก้ปัญหาของตนเอง **โดยไม่ให้ AI ช่วยตอบระหว่างการประเมิน**
- หาก Cycle 2 เปลี่ยนโจทย์ ความยาก ระดับการช่วยเหลือ หรือเวลาเรียน ต้องบันทึกให้ชัด เพื่อไม่ตีความความเปลี่ยนแปลงผิด
- ไม่มี control group จึงไม่อ้างสาเหตุเดี่ยว ไม่อ้างเหนือกว่า Generic AI และไม่สรุปเชิงทั่วไปเกินบริบท

---

## 5. Outcome, Measurement, and Data — Locked concepts; scoring pending

### 5.1 Outcomes

**Primary Outcome — LOCKED:** **Troubleshooting Performance / Diagnostic Reasoning**

**Additional/Secondary Outcomes (scope available; final instruments pending):**

- **Transfer of Learning** — สำคัญ และ **ต้องมี Transfer Task**
- Conceptual Knowledge — หากกำหนดแบบทดสอบ
- Confidence / Self-efficacy, Engagement, Satisfaction หรือประสบการณ์เรียนรู้ — วัดเท่าที่มีคำถามวิจัย/ทรัพยากรรองรับ
- Learning process evidence — คุณภาพของเหตุผล/การใช้หลักฐานจากชิ้นงาน บันทึก และ AI logs (ถ้าเก็บได้)

### 5.2 Troubleshooting Performance Rubric — Six dimensions LOCKED

| Dimension | ประเด็นประเมิน |
|---|---|
| 1. **Problem Identification** | ระบุอาการ/ปัญหาได้ชัด |
| 2. **Hypothesis Generation** | ตั้งสมมติฐานที่สมเหตุสมผล |
| 3. **Diagnostic Planning** | เลือกและจัดลำดับวิธีตรวจสอบ |
| 4. **Evidence Interpretation** | ใช้และตีความหลักฐานตรวจสอบ |
| 5. **Decision Making** | ตัดสินใจแก้ไขโดยให้เหตุผล |
| 6. **Verification** | ทดสอบและยืนยันผลหลังแก้ไข |

**NOT LOCKED:** เกณฑ์เชิงพฤติกรรมระดับคะแนน (เช่น 0–4), น้ำหนักคะแนน, การรวมคะแนน, เกณฑ์ผ่าน, รายละเอียดผู้ประเมิน, ความสอดคล้องระหว่างผู้ประเมิน และขั้นตอน validity/reliability ที่เหมาะกับแต่ละเครื่องมือ

### 5.3 Instruments and status

| Instrument / artifact | Role | Status |
|---|---|---|
| AI Learning Agent + 3 Persona Specifications | Intervention | แนวคิดพร้อม; ยังไม่สร้าง/ตรวจ behavior จริง |
| APT Lesson / Action Plans | Intervention | Model พร้อม; แผนรายกิจกรรมยังไม่เสร็จ |
| Hardware / Network Troubleshooting Case Set | Practice/assessment | มีรายการหัวข้อ; ยังไม่ล็อกโจทย์และระดับยาก |
| Baseline Knowledge Assessment | Context variable | ยังไม่สร้างฉบับใช้จริง |
| Performance Tasks + Six-dimension Rubric | Primary measurement | กำหนดมิติ; rubric และโจทย์ยังไม่ final |
| Transfer Task | Transfer evidence | จำเป็น; ยังไม่สร้างโจทย์จริง |
| Observation / Reflection Form | Action Research process | ต้องออกแบบ |
| AI Interaction Log | Supporting evidence | เก็บเมื่อระบบรองรับและได้รับความยินยอม; schema ยังไม่ final |
| Learner Experience Questionnaire | Optional secondary evidence | อยู่ในตัวเลือก; ยังไม่ final |

### 5.4 Suggested case domains — topic examples, NOT finalized items

**Hardware:** No Power, No Display, RAM/Storage, Overheating, Boot Failure, I/O  
**Network:** ไม่ได้รับ IP, 169.254.x.x, Gateway, DHCP, DNS, Internet unavailable, Slow Network

### 5.5 Data analysis principles — Locked approach, exact tests pending

- เน้น **descriptive evidence**: คะแนนรายบุคคล/รายมิติ ระดับ/รูปแบบพัฒนาการ และข้อมูลกระบวนการจากทั้งสองวงจร
- วิเคราะห์ **qualitative evidence** จาก field notes, ผลงาน, reflective logs และ interaction logs (เมื่อมี)
- ใช้การเปรียบเทียบก่อน–หลังหรือ paired statistical test เป็น **optional supplementary analysis** หลังตรวจขนาดตัวอย่างและคุณสมบัติข้อมูล
- อย่าตัดสินความสำเร็จด้วย p-value หรือความพึงพอใจเพียงตัวเดียว
- ไม่กรอกค่าสถิติใด ๆ ล่วงหน้า; จำนวนผู้เข้าร่วมและ missing data ต้องรายงานตามจริง

### 5.6 Ethics, privacy and quality safeguards — Must finalize before data collection

- ตรวจสอบข้อกำหนดจริยธรรม/การอนุญาตของสถานศึกษาและรายวิชา
- ขอความยินยอมอย่างเหมาะสมก่อนนำข้อมูลเพื่อวิจัย โดยแยกจากข้อผูกพันด้านการเรียนและคะแนน
- ครู/ผู้สอนเป็นผู้วิจัยด้วย ต้องลดแรงกดดันและป้องกันอคติในการประเมิน
- ใช้รหัสผู้เรียนแทนชื่อในตารางวิจัย/AI log, จำกัดสิทธิ์เข้าถึง, กำหนดระยะเก็บและลบข้อมูล
- ประเมินความเสี่ยงของข้อมูลส่วนบุคคลเมื่อใช้ AI/LLM ภายนอก; หลีกเลี่ยงการส่งข้อมูลระบุตัวบุคคลโดยไม่จำเป็น
- กำหนดการตรวจคุณภาพของ Rubric, performance tasks, questionnaires และความสอดคล้องของผู้ประเมิน **ตามความเหมาะสมของเครื่องมือ**; อย่าใช้ IOC/CVI/E1/E2 ทุกตัวโดยอัตโนมัติ

---

## 6. Conceptual Framework and Research Logic — Locked

```text
CLASSROOM LEARNING PROBLEM
  Prior knowledge differs; Knowledge–Practice Gap; Trial & Error
        ↓
THEORETICAL BASIS
  Scaffolding + Socratic Questioning + Diagnostic Reasoning
  + Personalized Support
        ↓
INTERVENTION
  Persona-based AI Learning Agent (3 Pedagogical Personas)
  inside APT: Assess → Persona-guided Problem Solving → Transfer & Test
        ↓
LEARNER'S OBSERVABLE PROCESS
  Observe → Hypothesis → Test → Evidence → Decision → Verify
        ↓
PRIMARY OUTCOME
  Troubleshooting Performance / Diagnostic Reasoning
        ↓
TRANSFER / SUPPORTING OUTCOMES
  Transfer Task; Conceptual Knowledge; Learning Experience (as scoped)
        ↑
ACTION RESEARCH IMPROVEMENT LOOP
  Cycle 1 Plan–Act–Observe–Reflect → Revised Plan → Cycle 2
```

**Required causal/explanatory chain in writing:**  
`Learning Problem → Learner Need → Theory → AI Persona Intervention → Mechanism → Observable Process → Outcome → Measurement`

**Interpretation boundary:** เป็น *proposed mechanism* ที่งานวิจัยจะตรวจจากหลักฐาน ไม่ใช่ผลพิสูจน์ว่า AI ทำให้เกิดการเปลี่ยนแปลงแล้ว

---

## 7. Report Architecture — Five Chapters (Template-aligned)

> ใช้ PDF ตัวอย่างรายงาน 5 บทเป็น baseline ด้าน **โครงสร้าง**; ปรับตัวอย่างที่เขียนสำหรับระดับโรงเรียนให้เข้ากับ **วิจัยปฏิบัติการในชั้นเรียนระดับมหาวิทยาลัย** ไม่คัดลอกสาระตัวอย่างมาปะปนกับข้อค้นพบของโครงการ

| Part | Chapter / section to write | Inputs / dependency | Current status |
|---|---|---|---|
| ส่วนต้น | ชื่อเรื่อง, บทคัดย่อ, คำสำคัญ, สารบัญตามข้อกำหนด | ผลการวิจัยจริงสำหรับ abstract | ยังไม่เขียน final |
| **Chapter 1: บทนำ** | ความเป็นมาและความสำคัญ, คำถามวิจัย, วัตถุประสงค์, (สมมติฐานถ้ามี), ขอบเขต, นิยามศัพท์เฉพาะ, ประโยชน์, กรอบแนวคิด | Baseline v1.0 + หลักฐานบริบทจริง + literature | **Ready to draft** |
| **Chapter 2: เอกสารและงานวิจัยที่เกี่ยวข้อง** | Classroom Action Research, Scaffolding, Socratic Questioning, AI in Education, Pedagogical Personas, Diagnostic Reasoning, Troubleshooting, การวัด Performance/Transfer, งานวิจัยที่เกี่ยวข้อง, สังเคราะห์กรอบแนวคิด | Literature จริงที่ตรวจสอบได้ | Outline พร้อม; ยังไม่เขียน review เชิงหลักฐาน |
| **Chapter 3: วิธีดำเนินการวิจัย** | กลุ่มเป้าหมาย, สองวงจร, intervention / lessons, เครื่องมือและคุณภาพเครื่องมือ, การเก็บข้อมูล, บันทึก reflection, จริยธรรม, วิเคราะห์ข้อมูล | Research Protocol + final instruments + actual implementation plan | Design draft; ยังไม่ final |
| **Chapter 4: ผลการวิเคราะห์ข้อมูล** | O1: ผลการพัฒนา/ปรับปรุง; O2: พัฒนาการ/Transfer; O3: ปัญหา/ข้อค้นพบ | ข้อมูลจริงหลังดำเนินงาน | **Not started — Do not fabricate** |
| **Chapter 5: สรุปผล อภิปรายผล และข้อเสนอแนะ** | สรุปตาม O1–O3, อภิปรายกับทฤษฎีและหลักฐาน, ข้อจำกัด, ข้อเสนอแนะ | Chapter 4 + verified literature | **Not started — Do not fabricate** |
| ส่วนท้าย | บรรณานุกรม, ภาคผนวก (แผนการสอน, Persona Specs, Rubric, Tasks, validation, reflection templates ฯลฯ) | เฉพาะเอกสารที่มีจริง | Pending |

### 7.1 Writing and formatting notes

- ตัวอย่างรายงาน 5 บทใช้ **TH Sarabun New** เป็นหลัก (ตัวอย่างชื่อบท 20 pt ตัวหนา, หัวข้อ 18 pt ตัวหนา, เนื้อหา 16 pt); ตรวจรายละเอียดตามตัวอย่างเมื่อจัดรูปเล่ม
- คู่มือสารนิพนธ์อีกฉบับแสดงแนวรูปแบบที่ต่างกันบางประการ (เช่น TH SarabunPSK และขนาดชื่อบท); **อย่าปรับตามคู่มือประกอบจนขัดกับ Template ที่ผู้วิจัยเลือก** โดยไม่ตรวจผู้สอน
- บทที่ 2 ต้องมี **งานวิจัยที่เกี่ยวข้องจริง**; ตัวอย่างกำหนดอย่างน้อย 5 เรื่อง (จัดทำให้เพียงพอและมีคุณภาพ ไม่เติมรายการอ้างอิงสมมติ)
- ไม่กำหนด **80/80 หรือ E1/E2** อัตโนมัติ เพราะ Primary Outcome เป็น Diagnostic Reasoning/Performance; ใช้เฉพาะเมื่อวัตถุประสงค์และรูปแบบเครื่องมือรองรับและมีเหตุผลทางวิธีวิจัย
- ทุกตารางผลการวิจัยและข้อสรุปต้องสัมพันธ์กับวัตถุประสงค์การวิจัย
- ห้ามนำตัวเลข/กราฟตัวอย่างใน PDF ไปใช้เป็นผลของโครงการ
- การอ้างอิง: ใช้รูปแบบที่ผู้สอน/สถาบันกำหนด พร้อมข้อมูลบรรณานุกรมที่ตรวจสอบได้; คู่มือเก่ามีรูปแบบ APA ตามยุคที่เผยแพร่ จึงต้องยืนยันรูปแบบฉบับใช้งานก่อนจัดรูปเล่มสุดท้าย

---

## 8. Status Register — What we have vs. do not have

### 8.1 Locked / available

- [x] ระบุปัญหาหลัก: Knowledge–Practice Gap / Trial & Error
- [x] ระบุกลุ่มเป้าหมาย: นักศึกษาปี 2 คณะครุศาสตร์ ประมาณ 20 คน พื้นฐานแตกต่างกัน
- [x] เลือก Classroom Action Research แบบ **2 วงจร** สำหรับนักศึกษาทั้งชั้น
- [x] ตัดการเปรียบเทียบ **Generic AI vs Persona AI** ออกจากการศึกษานี้
- [x] กำหนด 3 Pedagogical Personas ในระดับแนวคิด
- [x] กำหนด APT Troubleshooting Model
- [x] กำหนด Primary Outcome และกระบวนการ Diagnostic Reasoning
- [x] กำหนด Rubric 6 มิติในระดับโครงสร้าง
- [x] กำหนด Research Objectives / Research Questions v1.0 สำหรับร่างเล่ม
- [x] มีเอกสารตัวอย่างโครงสร้างรายงาน 5 บทและคู่มือประกอบ

### 8.2 Design pending (before implementation/data collection)

- [ ] ยืนยันชื่อเรื่อง Final / รายวิชาและภาคเรียน / จำนวนผู้เข้าร่วมจริง
- [ ] แผน 2 วงจรแบบ operational: กิจกรรมรายสัปดาห์, เครื่องมือสังเกต, Reflection Gate
- [ ] Persona Specification ทั้ง 3 แบบ (prompt/policy, behavior tests, selection rules, fallback)
- [ ] โจทย์ Hardware / Network ระดับฝึกและวัดจริง พร้อมความเทียบเคียง
- [ ] Rubric scoring descriptors, เกณฑ์แปลผล และแนวประเมินร่วมกัน
- [ ] Baseline / final / transfer assessments
- [ ] แบบบันทึก Observation / Reflection และข้อมูลที่จะเก็บใน AI logs
- [ ] แผนตรวจสอบคุณภาพเครื่องมือและหลักฐานที่ทำจริง
- [ ] จริยธรรม/ความยินยอม/ข้อมูลส่วนบุคคล
- [ ] ระบบ/LLM/Knowledge Base/เทคโนโลยีที่จะใช้จริง
- [ ] แผนวิเคราะห์ข้อมูลฉบับ operational

### 8.3 Execution/results not yet available

- [ ] AI Agent prototype ที่ผ่านการทดสอบพฤติกรรม
- [ ] ผลนำร่องและแก้ไขเครื่องมือ
- [ ] ข้อมูล Baseline / Cycle 1 / Cycle 2 / Transfer จริง
- [ ] ผลเชิงปริมาณและเชิงคุณภาพจากข้อมูลจริง
- [ ] บทที่ 4–5 ฉบับรายงานผล

---

## 9. Phase Plan / Next Actions

| Phase | Output / acceptance | Dependency |
|---|---|---|
| **P1. Research Design** | **Core v1.0 locked for drafting** | **DONE** |
| **P2. Chapter 1** | Draft v1 → Review → Refine → Lock | This baseline; verified context and references |
| **P3. Chapter 2** | Literature matrix + synthesis + verified citations | O1–O3 / RQ1–RQ3 / theoretical foundation |
| **P4. Research Protocol / Chapter 3** | Two-cycle action plan + measurement + ethics + analysis + Chapter 3 draft | Persona specifications, cases, rubric |
| **P5. Prototype and Pilot** | Persona behavior tests, validated tasks and instrument revisions | Approved protocol |
| **P6. Classroom Action Research** | Baseline, Cycle 1, reflection gate, Cycle 2, final / transfer | Permission and data collection readiness |
| **P7. Chapters 4–5 and finalization** | Results, discussion, recommendations, references, appendices | Actual data + analysis |

### Immediate next task

**เริ่มเขียนบทที่ 1 ฉบับเต็ม (Draft v1) จาก baseline นี้** โดยไม่อ้างว่ามีข้อมูลผลการทดลองแล้ว และกำกับจุดที่ต้องเติมหลักฐานบริบทจริง/งานวิจัยอ้างอิง จากนั้น Review → Refine → Lock ก่อนเริ่มบทถัดไป

### Minimum reliable completion rule

ทำงานเท่าที่จำเป็นเพื่อให้แต่ละรอบนำไปใช้ต่อได้อย่างถูกต้อง:

- ไม่เริ่มสร้างระบบ AI หรือเก็บข้อมูลก่อนมี Research Protocol และจริยธรรมที่เหมาะสม
- ไม่ทำ full research / statistical inference เมื่อยังไม่มี dataset จริง
- ไม่เพิ่ม persona, measurement หรือ secondary objectives จนขอบเขตเปลี่ยนโดยไม่ได้อนุมัติ
- หากแหล่งอ้างอิงยังไม่ตรวจสอบ ให้ใส่ `[REFERENCE REQUIRED]` แทนการเดา
- หากข้อมูลจากชั้นเรียนยังไม่ยืนยัน ให้ใส่ `[VERIFY FROM CLASSROOM]` แทนการสร้างข้อมูล

---

## 10. Decision Log / Change Control

| Date | Decision | Rationale | Impact / status |
|---|---|---|---|
| ก่อน 21 Oct 2026 | วางแนวคิด Pedagogical Persona 3 บทบาท และ APT Model | ปัญหา Knowledge–Practice Gap และพื้นฐานผู้เรียนแตกต่าง | Conceptual baseline retained |
| 21 Oct 2026 | ใช้ PDF ตัวอย่างรายงานวิจัย 5 บทเป็นหลักด้านโครงสร้าง | ทำเล่มตามแบบที่ได้รับ | Report template baseline |
| 21 Oct 2026 | ยืนยันผู้เรียนประมาณ 20 คน พื้นฐานแตกต่างกัน | กำหนดความเป็นไปได้ของ design | เลี่ยงการอนุมานเชิงเปรียบเทียบจาก n เล็ก |
| 25 Oct 2026 | เลือก **Classroom Action Research** แทนการทดลองสองกลุ่ม | เหมาะกับการปรับปรุงการสอนในชั้นเรียนจริง | Old two-group design superseded |
| 25 Oct 2026 | เลือก **2 cycles**, ทั้งชั้น; **Plan–Act–Observe–Reflect** | ให้มีวงจรสังเกตและปรับปรุงจริง | Core Research Design v1.0 locked for drafting |
| 25 Oct 2026 | Lock objectives/questions O1–O3 / RQ1–RQ3 สำหรับร่างเล่ม | ให้ chapter–measurement alignment ชัดเจน | Ready to start Chapter 1 |

### Rules for any future change

ถ้าต้องแก้ **ชื่อเรื่อง, objective, RQ, design, Persona, APT, primary outcome, data collection, ethics** ให้เขียน Change Note ก่อนเสมอ:

```text
Change ID:
Current baseline/version:
What changes:
Why / new evidence:
Impact on Chapters 1–5:
Impact on intervention/instruments/data:
What stays unchanged:
Recommendation:
Approver / decision:
Effective version/date:
```

- **ห้ามแก้สิ่งที่ Locked แบบเงียบ ๆ**
- ถ้าเป็นรายละเอียดเพิ่มเติมที่ไม่ขัด baseline ให้บันทึกเป็น draft/protocol amendment
- Versioning: minor (`v1.1`) สำหรับ clarification/operational addition; major (`v2.0`) สำหรับเปลี่ยน core methodology/objectives/outcomes
- เมื่ออนุมัติแล้ว อัปเดตไฟล์ baseline นี้และสรุปสิ่งที่เปลี่ยนใน decision log

---

## 11. Ready-to-paste context for a new chat / agent

> เราทำโครงการ **AI Persona Classroom Research** เพื่อเขียนรายงานวิจัยในชั้นเรียน 5 บท โปรดใช้ไฟล์ `AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md` เป็น source of truth สำหรับ design ที่ lock แล้ว งานเป็น **Classroom Action Research 2 วงจร** กับนักศึกษาครุศาสตร์ปี 2 ประมาณ 20 คน พื้นฐาน Hardware/Network ต่างกัน ไม่ทำ Generic AI vs Persona AI group comparison ใช้ **Pedagogical Personas 3 แบบ** (Foundation Tutor, Technician, Troubleshooting Coach) ผ่าน **APT** (Assess → Persona-guided Problem Solving → Transfer & Test) Primary Outcome คือ **Troubleshooting Performance / Diagnostic Reasoning** วัดด้วย Rubric 6 มิติ + Performance/Transfer Tasks โดย O1–O3 และ RQ1–RQ3 ตามไฟล์นี้เป็น baseline สำหรับร่างเล่ม ใช้ PDF ตัวอย่างรายงาน 5 บทเป็นหลักด้านโครงสร้าง ไม่สร้างข้อมูล/ผลวิจัย/แหล่งอ้างอิงที่ยังไม่มีหรือไม่ได้ตรวจสอบ หากจำเป็นต้องแก้ core decisions ให้แจ้ง change impact และรอ Review/Lock ก่อนดำเนินการต่อ **งานต่อไป: Chapter 1 Draft v1**.

---

**End of Master Baseline v1.0**  
*This document locks the research design for drafting; it does not certify completed empirical study, validated instruments, institutional approval, or finalized research results.*
