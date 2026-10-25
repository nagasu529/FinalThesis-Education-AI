# Chapter 3 Dependency Checklist and Preliminary Outline

**สถานะ:** Gate document เท่านั้น — ยังไม่ใช่บทที่ 3  
**เงื่อนไขเริ่มเขียน:** ผู้วิจัย Review/Approve/Lock บทที่ 1 แล้ว

## 1. Hard Gate

ห้ามเขียน Chapter 3 เป็น prose ฉบับเต็มจนกว่า:

- [ ] Chapter 1 ถูก lock
- [ ] ชื่อเรื่อง O1–O3 และ RQ1–RQ3 ถูกยืนยัน
- [ ] ขอบเขตกลุ่มเป้าหมาย เนื้อหา และระยะเวลาถูกยืนยัน
- [ ] ประเด็นที่มีผลต่อ intervention และ measurement ด้านล่างได้รับการตัดสินใจ

## 2. Required Decisions Before Drafting

### 2.1 Context and Participants

- [ ] สถาบัน คณะ หลักสูตร/สาขา
- [ ] ชื่อและรหัสรายวิชา
- [ ] ภาคเรียนและปีการศึกษา
- [ ] จำนวนผู้เรียนในชั้นและจำนวนผู้ยินยอมเข้าร่วมจริง
- [ ] เกณฑ์รวม/ไม่รวมข้อมูล และวิธีจัดการผู้ถอนตัวหรือข้อมูลขาดหาย

### 2.2 Two-Cycle Action Research Protocol

- [ ] เป้าหมายของ Cycle 1 และ Cycle 2
- [ ] กิจกรรม Plan–Act–Observe–Reflect ของแต่ละวงจร
- [ ] หลักฐานขั้นต่ำในแต่ละขั้น
- [ ] Reflection Gate: อะไรเปลี่ยน เพราะหลักฐานใด และกระทบกิจกรรม/เครื่องมืออย่างไร
- [ ] ตารางดำเนินงานจริง

### 2.3 AI Persona Intervention

- [ ] Persona specification ทั้ง 3 แบบ
- [ ] วิธีเลือก/กำหนด Persona
- [ ] เงื่อนไขเปลี่ยน Persona ถ้ามี
- [ ] กติกา explanation, question, hint, feedback และ answer revealing
- [ ] fallback และการจัดการคำตอบผิด/ไม่แน่นอน
- [ ] ระบบ/LLM/provider และ versioning
- [ ] behavior tests ก่อนใช้กับผู้เรียน

### 2.4 Learning Activities and Cases

- [ ] โครงสร้างกิจกรรม APT ในแต่ละครั้ง
- [ ] โจทย์ Hardware และ Network ที่ใช้ฝึก
- [ ] Baseline, final และ transfer cases
- [ ] หลักฐานความเทียบเคียงของระดับความยาก
- [ ] แยกเงื่อนไข “งานฝึกที่ AI ช่วย” กับ “งานประเมินอิสระที่ AI ไม่ช่วย”

### 2.5 Instruments and Quality

- [ ] Baseline knowledge/context assessment ถ้าใช้
- [ ] Performance tasks
- [ ] Rubric 6 มิติพร้อม scoring descriptors
- [ ] Transfer task
- [ ] Observation form
- [ ] Reflection form
- [ ] AI interaction log schema ถ้าเก็บ
- [ ] Learner experience questionnaire เฉพาะเมื่อสัมพันธ์กับคำถามวิจัย
- [ ] วิธีตรวจ content validity, reliability หรือ inter-rater agreement ตามชนิดเครื่องมือ
- [ ] ผล pilot และรายการปรับปรุงเครื่องมือ

### 2.6 Ethics and Data Governance

- [ ] ข้อกำหนดจริยธรรม/การอนุญาตของสถาบัน
- [ ] กระบวนการขอความยินยอมที่แยกจากคะแนนและลดแรงกดดัน
- [ ] การจัดการบทบาทผู้สอน-ผู้วิจัยและอคติ
- [ ] รหัสผู้เรียนและการแยกข้อมูลระบุตัวบุคคล
- [ ] สิทธิ์เข้าถึง ระยะเก็บรักษา และวิธีลบข้อมูล
- [ ] ข้อมูลที่ส่งไปยัง AI ภายนอกและมาตรการลดความเสี่ยง
- [ ] วิธีใช้ผลงานหรือ interaction log อย่างเป็นธรรม

### 2.7 Data Analysis Plan

- [ ] Mapping หลักฐานกับ O1–O3/RQ1–RQ3
- [ ] Descriptive analysis รายบุคคล รายมิติ และภาพรวม
- [ ] วิธีวิเคราะห์พัฒนาการระหว่าง Baseline/Cycle 1/Cycle 2/Final/Transfer
- [ ] Qualitative coding และ audit trail
- [ ] วิธีบูรณาการหลักฐานเชิงปริมาณและเชิงคุณภาพ
- [ ] เงื่อนไขก่อนใช้ paired inferential test ถ้าจำเป็น
- [ ] วิธีรายงาน missing data และข้อจำกัด

## 3. Preliminary Chapter 3 Outline

หัวข้อต่อไปนี้เป็นโครงร่างเพื่อเตรียม dependency เท่านั้น ยังไม่เติมข้อความเชิงวิธีวิจัย

1. วิธีดำเนินการวิจัยและภาพรวมการออกแบบ
2. บริบทการวิจัยและกลุ่มเป้าหมาย
3. กระบวนการวิจัยปฏิบัติการในชั้นเรียน 2 วงจร
   - Cycle 1: Plan–Act–Observe–Reflect
   - Reflection Gate
   - Cycle 2: Re-plan–Act–Observe–Reflect
4. นวัตกรรมและการจัดการเรียนรู้
   - AI Learning Agent
   - Persona 3 แบบ
   - APT Troubleshooting Model
   - ชุดสถานการณ์ Hardware/Network
5. เครื่องมือที่ใช้ในการวิจัย
   - เครื่องมือดำเนินการ/นวัตกรรม
   - เครื่องมือเก็บรวบรวมข้อมูล
6. ขั้นตอนการสร้างและตรวจคุณภาพเครื่องมือ
7. การเก็บรวบรวมข้อมูล
8. การวิเคราะห์ข้อมูล
9. จริยธรรมการวิจัยและการคุ้มครองข้อมูล
10. ตาราง traceability: O/RQ → Evidence → Instrument → Analysis → Chapter 4 output

## 4. Readiness Rule

Chapter 3 พร้อมเริ่มร่างเมื่อ checklist ที่มีผลต่อวิธีวิจัยผ่านการตัดสินใจและ Chapter 1 ถูก lock แล้ว หากยังขาดเพียงถ้อยคำหรือรายละเอียดเล็กน้อยที่ไม่เปลี่ยน design สามารถใช้ placeholder ชั่วคราวได้ แต่ห้ามเดาจำนวนผู้เข้าร่วม กิจกรรมจริง เครื่องมือ ผลตรวจคุณภาพ จริยธรรม หรือสถิติ

