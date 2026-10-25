# Data Dictionary & Research Export Specification

> **ระบบ:** AI Persona Classroom Simulator  
> **เวอร์ชันเอกสาร:** v1.0  
> **วันที่อนุมัติ:** 25 ตุลาคม 2569  
> **มาตรฐานความปลอดภัย:** Zero Raw PII / Provenance Preservation / Cryptographic Auditing  

---

## 1. วัตถุประสงค์ (Purpose)

เอกสารพจนานุกรมข้อมูล (Data Dictionary) ฉบับนี้จัดทำขึ้นเพื่ออธิบายโครงสร้าง ชนิดข้อมูล และความหมายของข้อมูลที่ส่งออกจากการทดลองวิจัยเชิงปฏิบัติการในชั้นเรียน (Classroom Action Research - CAR) โดยครอบคลุมทั้ง 3 ระดับสิทธิ์ (Export Profiles):
1. `research-analysis` — ข้อมูลสำหรับการวิเคราะห์ทางสถิติและวิจัยในวิทยานิพนธ์ (ตัดข้อมูลดิบที่ถูกบล็อกออกทั้งหมด)
2. `expert-review` — ข้อมูลสำหรับการประเมินของผู้ทรงคุณวุฒิด้านเทคโนโลยีสารสนเทศและการศึกษา
3. `audit-private` — ข้อมูลตรวจสอบภายในระบบ (เก็บบนเครื่อง Local เท่านั้น ห้ามเผยแพร่)

---

## 2. ข้อมูลไฟล์ส่งออก (Export Artifacts)

### 2.1 `transcripts.jsonl` (ประวัติการสนทนาทีละเทิร์น)

ไฟล์บันทึกข้อความการสนทนาและการโต้ตอบระหว่างผู้เรียนกับ AI Persona ในรูปแบบ JSON Lines

| ฟิลด์ (Field) | ชนิดข้อมูล (Type) | ความหมายและคำอธิบาย | ตัวอย่างค่า |
| :--- | :--- | :--- | :--- |
| `message_id` | Integer | ลำดับข้อความในฐานข้อมูล | `101` |
| `session_id` | String(64) | รหัสระบุเซสชันการเรียนรู้เฉพาะ | `sess_4a8b1c9d2e3f` |
| `student_pseudonym` | String(64) | รหัสนามแฝงของผู้เรียน (ห้ามใช้ชื่อจริง) | `STD_01`, `STD_15` |
| `case_id` | String(64) | รหัสกรณีปัญหาจำลองที่ได้รับ | `no_display_ram`, `dhcp_ip` |
| `assigned_persona` | String(64) | บทบาท Persona ที่ระบบจัดสรรให้ | `foundation_tutor`, `technician` |
| `activity_mode` | String(64) | โหมดของกิจกรรม | `learning`, `baseline`, `post`, `transfer` |
| `role` | String(16) | ผู้ส่งข้อความ (`user` หรือ `assistant`) | `user`, `assistant` |
| `visible_content` | Text | ข้อความที่ผู้เรียนมองเห็นบนหน้าจอ | `ลองตรวจ RAM หรือยังครับ` |
| `raw_content` | Text | ข้อความดิบจากโมเดลก่อนผ่าน Guardrail *(เฉพาะ `audit-private`)* | `[Raw output text]` |
| `model_requested` | String(64) | ชื่อโมเดลที่เรียกขอตามสัญญา | `gpt-6.1-sol` |
| `model_reported` | String(64) | ชื่อโมเดลจริงที่ให้บริการ | `gpt-6.1-sol-2026-10` |
| `reasoning_effort` | String(16) | ระดับการคิดวิเคราะห์เชิงลึก | `medium` |
| `prompt_version` | String(16) | รุ่นของ Prompt Bundle | `v1.0` |
| `case_version` | String(16) | รุ่นของกรณีปัญหา | `v1.0` |
| `created_at` | ISO-8601 | วันและเวลาที่บันทึก (UTC) | `2026-10-25T08:30:00Z` |

---

### 2.2 `events.csv` (ตารางสรุปเซสชันผู้เรียน)

บันทึกภาพรวมระดับเซสชันสำหรับนำเข้าซอฟต์แวร์วิเคราะห์ทางสถิติ (เช่น R, SPSS, Python Pandas)

| คอลัมน์ (Column) | ชนิดข้อมูล (Type) | คำอธิบาย |
| :--- | :--- | :--- |
| `session_id` | String | รหัสเซสชันเฉพาะ |
| `student_pseudonym` | String | รหัสนามแฝงผู้เรียน |
| `case_id` | String | รหัสกรณีศึกษา |
| `assigned_persona` | String | บทบาทของ AI Agent |
| `activity_mode` | String | โหมดกิจกรรม (learning/baseline/post/transfer) |
| `is_active` | Boolean | สถานะของเซสชัน (True=กำลังเปิด, False=ปิดแล้ว) |
| `created_at` | ISO-8601 | เวลาเริ่มต้นเซสชัน |

---

### 2.3 `incidents.csv` (บันทึกเหตุการณ์ความปลอดภัยและการละเมิด)

บันทึกเหตุการณ์ที่ถูกระบบตรวจจับและแทรกแซงโดย Guardrail เพื่อการประเมินความปลอดภัยในการวิจัย

| คอลัมน์ (Column) | ชนิดข้อมูล (Type) | คำอธิบาย |
| :--- | :--- | :--- |
| `incident_id` | Integer | รหัสเหตุการณ์ |
| `session_id` | String | รหัสเซสชันที่เกิดเหตุการณ์ |
| `incident_type` | String | ประเภทเหตุการณ์ (`input_pii_detected`, `early_root_cause_disclosure`, `missing_safety_warning`) |
| `severity` | String | ระดับความรุนแรง (`warning`, `high`, `critical`) |
| `details` | Text | รายละเอียดเพิ่มเติมหรือหมวดหมู่ที่ละเมิด |
| `created_at` | ISO-8601 | เวลาที่เกิดเหตุการณ์ |

---

### 2.4 `config_manifest.json` (ข้อมูลตรวจสอบความถูกต้องทางวิชาการ)

บันทึกความเชื่อมโยงของข้อมูล (Provenance Linkage) และค่า Hash ทางคณิตศาสตร์:
- `export_profile`: ระดับสิทธิ์ของการส่งออก
- `exported_at`: วันเวลาที่ทำการ Export
- `summary_counts`: จำนวนแถวและรายการทั้งหมดในฐานข้อมูล
- `prompt_bundle_hashes`: ค่า SHA-256 ของชุด Prompt ทั้ง 3 บทบาท
- `master_baseline_hash`: ค่า SHA-256 ของเอกสารแม่บทวิจัย (`3aea1edf...`)

---

### 2.5 `checksums.sha256` (รหัสตรวจสอบความถูกต้องของไฟล์)

รวบรวมค่า SHA-256 Checksums ของไฟล์ทั้งหมดในโฟลเดอร์ส่งออก เพื่อป้องกันการแก้ไข ดัดแปลง หรือปลอมแปลงข้อมูลหลังการทดลอง (Data Tampering Prevention)
