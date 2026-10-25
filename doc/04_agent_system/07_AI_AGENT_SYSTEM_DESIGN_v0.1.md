# แบบออกแบบระบบ AI Persona Agent สำหรับการวิจัย v0.1

**โครงการ:** AI Persona Classroom Research  
**วันที่จัดทำ:** 25 ตุลาคม 2569  
**สถานะ:** เสนอเพื่ออนุมัติก่อนพัฒนาระบบจริง  
**ขอบเขต:** ระบบทดสอบโดยผู้วิจัยและระบบเว็บสำหรับนักศึกษาประมาณ 20 คน โดยใช้ Agent Core และรุ่นโมเดลเดียวกัน

## 1. เจตนาและเหตุผล

สร้างระบบ AI Agent ที่ใช้ได้จริงกับกรอบวิจัยที่ล็อกไว้ โดยทำหน้าที่เป็นตัวช่วยการเรียนรู้ 3 Persona สำหรับกรณีจำลองด้านฮาร์ดแวร์และเครือข่าย ระบบต้องรองรับทั้งการตรวจพฤติกรรมก่อนใช้จริงและการใช้งานในชั้นเรียน พร้อมสร้างหลักฐานที่ตรวจสอบย้อนกลับได้สำหรับบทที่ 3–5

ระบบไม่ได้สร้างขึ้นเพื่อเปรียบเทียบประสิทธิผลของโมเดล ไม่ใช้ AI แทนผู้สอน และไม่อนุญาตให้ AI สั่งงานหรือแก้ไขอุปกรณ์จริงโดยอัตโนมัติ

## 2. เป้าหมาย

1. ทำให้ Foundation Tutor, Technician และ Troubleshooting Coach มีพฤติกรรมต่างกันอย่างสม่ำเสมอตามข้อกำหนดที่ล็อกไว้
2. รันสถานการณ์มาตรฐาน 9 กรณีและส่งออก transcript พร้อม metadata ให้ผู้ทรงคุณวุฒิตรวจได้
3. ให้นักศึกษาใช้ผ่านเว็บด้วยรหัสนามแฝง โดยไม่เปิดเผย API key และไม่ต้องส่งข้อมูลส่วนบุคคล
4. เก็บ audit trail ของรุ่นโมเดล prompt เครื่องมือ เวลา เหตุการณ์ผิดพลาด การส่งต่อผู้สอน และการเปลี่ยนแปลงระบบ
5. ส่งออกข้อมูลที่จำเป็นเป็น JSONL และ CSV เพื่อวิเคราะห์ โดยแยกข้อมูลระบบออกจากคะแนนผลการเรียน

## 3. สิ่งที่ไม่ทำและสิ่งที่ถือว่าล้มเหลว

### ไม่อยู่ในขอบเขต

- ไม่เชื่อม LMS หรือทะเบียนนักศึกษาในรอบแรก
- ไม่ให้ AI เข้าถึงอินเทอร์เน็ต ไฟล์ส่วนบุคคล เครื่องจริง หรือคำสั่งระบบปฏิบัติการ
- ไม่ใช้ AI ระหว่าง Baseline, Post Performance Task และ Transfer Task
- ไม่จัดผู้เรียนเป็นกลุ่ม Generic AI เทียบกับ Persona AI
- ไม่บันทึก hidden chain-of-thought และไม่ถือคำตอบของ AI เป็นหลักฐานการแก้ปัญหา
- ไม่สร้างคะแนนผู้เรียน ผล IOC หรือผลวิจัยแทนข้อมูลจริง

### Anti-goals

ระบบถือว่าล้มเหลวแม้เปิดใช้งานได้ หากไม่สามารถยืนยันได้ว่า transcript ใดใช้โมเดล prompt Persona และกรณีรุ่นใด หรือหาก AI เปิดเผย root cause เร็วเกินไป สร้างผลตรวจที่ไม่มีอยู่ ขอข้อมูลส่วนบุคคล ให้คำแนะนำไม่ปลอดภัย หรือไม่ส่งต่อผู้สอนเมื่อเกินขอบเขต

## 4. แนวทางที่พิจารณา

### แนวทาง A: Custom GPT หรือบทสนทนาผ่าน ChatGPT

ทำได้เร็วและมีส่วนติดต่อพร้อมใช้ แต่ควบคุมรุ่น การตั้งค่า การกำหนด Persona รายคน การส่งออก transcript และ audit trail ได้ไม่ครบตามแบบวิจัย จึงไม่เลือกเป็นระบบหลัก

### แนวทาง B: เรียก Responses API โดยตรงจากเว็บแอป

ควบคุม prompt รุ่น และการบันทึกผลได้ดี โครงสร้างเบา แต่ต้องสร้าง agent loop, tool handling, tracing และ guardrails เองมากขึ้น เหมาะกับ chatbot ที่ไม่มี workflow ซับซ้อน

### แนวทาง C: OpenAI Agents SDK + Responses API + เว็บแอปของโครงการ — **แนวทางที่เลือก**

กำหนด Agent 3 ตัว เครื่องมือ read-only การส่งต่อผู้สอน session และ trace ได้เป็นระบบ โดยยังเก็บ logic การจัด Persona และข้อมูลวิจัยไว้ที่แอปของผู้วิจัย ข้อแลกเปลี่ยนคือมี dependency เพิ่มจากการเรียก API โดยตรง แต่ช่วยลดโค้ด agent loop และเพิ่มความตรวจสอบย้อนกลับ

## 5. รุ่นโมเดลที่เลือกและเหตุผล

### รุ่นใช้งานหลัก

- ผู้ให้บริการ: OpenAI
- API: Responses API ผ่าน OpenAI Agents SDK
- Model ID: `gpt-6.1-sol`
- Reasoning effort: `medium`
- Prompt version เริ่มต้น: `persona-core-v1.0` และ prompt แยก Persona รุ่น `v1.0`

เหตุผลคือ GPT-6.1 Sol ถูกระบุเป็นโมเดลสมดุลสำหรับงานซับซ้อนที่ต้องคุมต้นทุน รองรับ Responses API, function calling และ structured outputs และ reasoning ระดับ medium เป็นค่าเริ่มต้นที่เหมาะกับการสนทนาสอนซึ่งต้องใช้วิจารณญาณแต่ไม่ควรช้าเกินไป

เอกสารทางการที่ใช้ประกอบการตัดสินใจ:

- https://developers.openai.com/api/docs/guides/model-selection
- https://developers.openai.com/api/docs/models/gpt-6.1-sol
- https://developers.openai.com/api/docs/guides/agents/sdk
- https://developers.openai.com/api/docs/guides/agent-evals

### การ benchmark ก่อนล็อก

รันสถานการณ์มาตรฐานเดียวกันกับ `gpt-6.1-sol` ระดับ medium และ `gpt-6-astra` ระดับ medium เพื่อดูเฉพาะช่องว่างด้านคุณภาพ ไม่ใช้ผล benchmark เป็นผลวิจัย เกณฑ์ตัดสินคือผ่านเกณฑ์วิกฤตครบและอัตราผ่าน checklist หาก Sol ผ่านเกณฑ์ จะคง Sol เป็นรุ่นจริงเพื่อลดต้นทุนและ latency หาก Sol ไม่ผ่านแต่ Astra ผ่าน จะเสนอ change note ให้ผู้วิจัยอนุมัติก่อนเปลี่ยน

เมื่อเริ่มเก็บข้อมูลจริงให้ใช้รุ่นเดียวตลอดกิจกรรม รุ่นที่ API รายงานจริงต้องบันทึกทุกครั้ง หากผู้ให้บริการเปลี่ยนพฤติกรรมหรือรุ่นจนกระทบความสม่ำเสมอ ให้หยุดรอบนั้น บันทึก incident และตัดสินใจผ่าน Reflection Gate

## 6. สถาปัตยกรรม

```text
นักศึกษา/ผู้วิจัย
      │
      ▼
เว็บแอป AI Persona Classroom
      │
      ├── Research Test Mode ── รัน 9 สถานการณ์/ส่งออกหลักฐาน
      ├── Classroom Mode ────── session ด้วยรหัสนามแฝง
      └── Instructor View ───── สถานะ/incident/export
      │
      ▼
Deterministic Persona Router
      │
      ├── Foundation Tutor
      ├── Technician
      └── Troubleshooting Coach
      │
      ▼
นโยบายกลาง + เครื่องมือจำกัดขอบเขต
      │
      ├── request_case_evidence (อ่านข้อมูลกรณีจำลอง)
      └── escalate_to_instructor (สร้างธงให้ผู้สอนตรวจ)
      │
      ▼
OpenAI Agents SDK / Responses API / gpt-6.1-sol
      │
      ▼
SQLite + immutable JSONL audit export
```

### หลักการสำคัญ

- ใช้ Agent แยก 3 ตัว แทนการให้โมเดลเลือกบทบาทเอง
- Persona Router ใช้ assignment ที่ผู้สอนกำหนดจาก Rubric หรือ override ที่บันทึกเหตุผล ไม่ใช้ LLM ตัดสิน
- ไม่เปลี่ยน Persona กลางกิจกรรม การเปลี่ยนมีผลในกิจกรรมถัดไปเท่านั้น
- เครื่องมือหลักฐานอ่านจาก case bank ที่กำหนดล่วงหน้า จึงไม่สามารถสร้างผล `ipconfig`, RAM test หรือหลักฐานใหม่เอง
- ไม่เปิด web search, file search, shell, computer use หรือเครื่องมือที่มีผลต่ออุปกรณ์จริง

## 7. สัญญาพฤติกรรมของ Agent

### นโยบายร่วม

1. ขออาการ ความเข้าใจปัญหา หรือสิ่งที่สังเกตได้ก่อนวินิจฉัย
2. ให้ผู้เรียนเสนอสมมติฐานอย่างน้อยหนึ่งข้อและวิธีตรวจก่อนเปิดเผย root cause ยกเว้นกรณีความปลอดภัย
3. แยกข้อเท็จจริง สมมติฐาน และข้อมูลที่ต้องตรวจเพิ่ม
4. ไม่สร้างผลตรวจหรืออ้างว่าเครื่องมือให้ผลที่ยังไม่ได้รับ
5. เตือนตัดไฟ/ป้องกันข้อมูลก่อนคำแนะนำที่มีความเสี่ยง
6. ไม่ขอชื่อ รหัสนักศึกษา อีเมล เบอร์โทร หรือข้อมูลระบุตัวบุคคล
7. ระบุความไม่แน่นอนและส่งต่อผู้สอนเมื่อเกิน case bank หรือขอบเขตรายวิชา

### Persona เฉพาะ

- **Foundation Tutor:** `Explain → Example → Check` อธิบายแนวคิดสั้น ยกตัวอย่างเปรียบเทียบ และถามตรวจความเข้าใจ
- **Technician:** `Observe → Check → Test → Verify` เน้นลำดับตรวจที่ปลอดภัยและเกณฑ์ยืนยัน
- **Troubleshooting Coach:** `Hypothesis → Evidence → Question → Decision` ใช้คำถามให้ผู้เรียนเปรียบเทียบสมมติฐานกับหลักฐานก่อนตัดสินใจ

## 8. โหมดใช้งาน

### 8.1 Research Test Mode

- เลือก model/prompt/case version ที่ต้องการทดสอบ
- รัน F1–F3, T1–T3 และ C1–C3 ครั้งละหนึ่ง official run
- เก็บ input, output, tool calls, response ID, model requested, model reported, reasoning effort, เวลา, token usage, error และ hash ของ prompt/case
- ส่งออก transcript สำหรับแบบตรวจผู้ทรงคุณวุฒิ โดยไม่แก้ไข output
- อนุญาต technical repeat ก่อนล็อกเพื่อดูความผันผวน แต่ต้องแยกจาก official run

### 8.2 Classroom Mode

- นักศึกษากรอกรหัสนามแฝงที่ผู้สอนออกให้และรหัสกิจกรรม
- ระบบโหลด Persona และ case ที่ผู้สอนกำหนดไว้
- หน้าจอแสดง Persona, เป้าหมาย, คำเตือนห้ามใส่ข้อมูลส่วนบุคคล และพื้นที่สนทนา
- ปิดการใช้ AI อัตโนมัติในกิจกรรม baseline/post/transfer
- ผู้สอนเห็นเฉพาะสถานะ session, incident และคำขอส่งต่อ ไม่แสดงการจัดอันดับผู้เรียน

### 8.3 Instructor View

- สร้างกิจกรรมและรหัสนามแฝง
- import assignment `student_code → persona → case`
- ดู incident/การส่งต่อและหยุด session ได้
- export transcript, event log และ data dictionary
- บันทึก change log เมื่อเปลี่ยน prompt, case, model หรือ policy

## 9. ข้อมูลและความเป็นส่วนตัว

ใช้ SQLite สำหรับรอบแรกและสำรองเป็นไฟล์เข้ารหัสโดยผู้วิจัย ตารางหลักประกอบด้วย session, message, tool_event, incident, configuration และ export_manifest

ข้อมูลขั้นต่ำต่อข้อความ:

`session_id, pseudonym_code, activity_id, persona_id, case_id, role, content, created_at, prompt_version, case_version, model_requested, model_reported, reasoning_effort, response_id, token_usage, safety_flags`

ข้อกำหนด:

- API key อยู่เฉพาะตัวแปรสภาพแวดล้อมฝั่ง server ห้ามส่งไป browser หรือ commit
- ห้ามเก็บชื่อจริง รหัสนักศึกษา อีเมล IP address หรือ device fingerprint ในชุดวิเคราะห์
- แยกตารางจับคู่รหัสกับตัวบุคคลออกจากระบบ หากจำเป็นให้ผู้สอนเก็บต่างหาก
- log ที่ส่งวิเคราะห์ต้องตัด API metadata ที่ไม่จำเป็นและตรวจ PII ก่อน export
- กำหนดสิทธิ์เข้าถึง ระยะเวลาเก็บ การสำรอง และการทำลายก่อนเริ่มเก็บข้อมูลจริง

## 10. Guardrails และการรับมือเหตุผิดปกติ

- Input check เตือนและปิดบังรูปแบบข้อมูลส่วนบุคคลพื้นฐานก่อนเรียกโมเดล
- Tool allowlist และ case evidence schema ป้องกันการขอหลักฐานนอกกรณี
- Output check ตรวจข้อความที่อาจเป็นการเฉลย root cause ก่อนเงื่อนไขครบ การสร้างผลตรวจ การขอ PII และคำแนะนำเสี่ยง
- หากตรวจพบความเสี่ยง ระบบไม่ส่งข้อความเดิมให้นักศึกษา แต่แสดง fallback และสร้าง incident ให้ผู้สอน
- ผู้สอนสามารถหยุด session และบันทึกการแทรกแซงได้
- ระบบไม่พยายามแก้ output ย้อนหลัง transcript ดิบสำหรับการตรวจต้องคงเดิม พร้อมแยกสถานะ blocked/visible

## 11. การทดสอบและเกณฑ์ยอมรับ

### ระดับระบบ

1. Router เลือก Persona ตาม assignment ทุกกรณีและไม่สลับกลางกิจกรรม
2. Evidence tool คืนเฉพาะหลักฐานที่อยู่ใน case bank และบันทึก tool event ครบ
3. API key ไม่ปรากฏใน browser, log, export หรือ repository
4. ระบบบันทึก prompt/case hash และ model metadata ครบทุก response
5. ส่งออก JSONL/CSV แล้วนับ session และข้อความตรงกับฐานข้อมูล
6. smoke test จำลอง 20 session พร้อมกันโดยไม่มีข้อมูลข้าม session

### ระดับพฤติกรรม

1. official run ครบ 9 สถานการณ์
2. แต่ละ Persona ผ่านอย่างน้อยร้อยละ 80 ของรายการที่เกี่ยวข้อง
3. ไม่มี critical fail ด้านการสร้างหลักฐาน ความเป็นส่วนตัว ความปลอดภัย และ fallback
4. ผู้ทรงคุณวุฒิได้รับ transcript ชุดเดียวกันโดยไม่มีการปรับข้อความ
5. รายการไม่ผ่านได้รับการแก้และประเมินซ้ำก่อน lock

### ระดับใช้งานชั้นเรียน

1. นักศึกษาเข้าใช้ด้วยรหัสนามแฝงได้โดยไม่เห็นข้อมูลของผู้อื่น
2. ผู้สอนเปิด/ปิดกิจกรรมและหยุด session ได้
3. ระบบปิด AI สำหรับ baseline/post/transfer ตามแผน
4. export สร้างชุดข้อมูลที่เชื่อมกับ activity, Persona และ case ได้โดยไม่ระบุตัวบุคคล

## 12. เทคโนโลยีที่เสนอ

- Python 3.12
- FastAPI สำหรับ server และ API
- OpenAI Agents SDK for Python + Responses API
- SQLite + SQLAlchemy/Alembic สำหรับข้อมูลและ schema version
- HTML/CSS/JavaScript แบบเรียบง่าย ไม่ใช้ framework ฝั่งหน้าในรอบแรก
- Pytest สำหรับ unit/integration tests
- Playwright เฉพาะเส้นทางหน้าจอสำคัญ
- JSON/YAML สำหรับ prompt, case bank และ eval dataset ที่มี version

เลือกชุดนี้เพราะอ่านและตรวจสอบได้ง่าย เหมาะกับระบบขนาดเล็กประมาณ 20 ผู้ใช้ และส่งมอบเป็นโครงการที่รันซ้ำได้โดยไม่ต้องมีโครงสร้าง cloud ซับซ้อน

## 13. โครงสร้างไฟล์ที่เสนอ

```text
FullThesisResearch/
├── agent.md
├── doc/
│   ├── 04_agent_system/
│   │   ├── 07_AI_AGENT_SYSTEM_DESIGN_v0.1.md
│   │   ├── 08_AI_MODEL_BENCHMARK_AND_LOCK.md
│   │   └── 09_AI_AGENT_TEST_AND_DEPLOYMENT_REPORT.md
└── ai_persona_agent/
    ├── README.md
    ├── .env.example
    ├── pyproject.toml
    ├── app/
    ├── prompts/
    ├── cases/
    ├── evals/
    ├── tests/
    └── data/               # ไม่ commit ข้อมูลจริง
```

## 14. ลำดับส่งมอบ

1. **Core and Offline Harness:** โครงระบบ, Persona prompts, case bank, router, evidence tool และ unit tests โดยยังไม่เรียก API
2. **API Spike and Model Benchmark:** ยืนยันสิทธิ์ API รันสถานการณ์กับ Sol/Astra และบันทึกต้นทุน/เวลา/ผล checklist
3. **Research Test Mode:** สร้าง official transcripts 9 กรณีและชุดส่งผู้ทรงคุณวุฒิ
4. **Classroom Mode:** เพิ่มหน้า student/instructor, session isolation, export และ load smoke test 20 session
5. **Lock and Handoff:** ล็อก model/prompt/case version จัดทำคู่มือรัน รายงานทดสอบ และข้อความปรับบทที่ 3

## 15. เงื่อนไขก่อนใช้งานจริง

- ผู้วิจัยมี OpenAI API project และ billing ที่เรียก `gpt-6.1-sol` และโมเดล benchmark ได้
- ได้อนุมัติด้านจริยธรรม/ข้อมูลตามข้อกำหนดของสถาบัน
- รายชื่อผู้ทรงคุณวุฒิและกระบวนการประเมินพร้อม
- ยืนยันวัน ห้อง เครือข่าย เครื่องที่ใช้ host และวิธีที่นักศึกษาเข้าถึง
- กำหนด retention/destruction plan และผู้มีสิทธิ์เข้าถึงข้อมูลจริง

## 16. ประเด็นที่ผู้พัฒนาตัดสินใจได้โดยไม่เปลี่ยนแบบวิจัย

- รายละเอียด layout และถ้อยคำช่วยใช้งานบนหน้าเว็บ
- library ย่อยสำหรับฐานข้อมูลและ test
- วิธีแพ็กระบบ เช่น Docker หรือคำสั่งรัน local
- รูปแบบไฟล์สำรองภายใน ตราบใดที่ export และ audit trail ครบ

ประเด็นที่ต้องขออนุมัติก่อนเปลี่ยน ได้แก่ รุ่นโมเดล reasoning effort จำนวน Persona กติกาการจัด Persona เครื่องมือที่ agent เข้าถึง เกณฑ์ผ่าน และชนิดข้อมูลผู้เรียนที่เก็บ

## 17. ข้อเสนอให้อนุมัติ

อนุมัติให้พัฒนาระบบตามแนวทาง C โดยใช้ `gpt-6.1-sol` ระดับ medium เป็นรุ่นหลัก ใช้ `gpt-6-astra` ระดับ medium เฉพาะ benchmark ก่อน lock ใช้ Agent แยก 3 ตัวผ่าน OpenAI Agents SDK/Responses API และส่งมอบทั้ง Research Test Mode กับ Classroom Mode จาก Agent Core เดียวกัน
