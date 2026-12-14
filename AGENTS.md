# Agent Instructions & Router

เอกสารข้อกำหนด กฎเกณฑ์ อำนาจหน้าที่ และระเบียบวิธีวิจัยทั้งหมดของโครงการนี้ถูกรวบรวมไว้ที่ [agent.md](./agent.md) เพียงแหล่งเดียว และสถานะล่าสุดพร้อมรายละเอียดการส่งต่องานอยู่ที่ [CURRENT_HANDOFF.md](./CURRENT_HANDOFF.md)

## สถานะโครงการปัจจุบัน (As of 15 ธันวาคม 2569)
- **บทความวิจัย 10 หน้า (`latex/research_article_10pages.tex`):** **Submitted เรียบร้อยแล้ว** — ใช้เป็นฐานตัวเลขและผลลัพธ์แม่บท (Single Numerical Truth) ของโครงการทั้งหมด
- **เล่มการศึกษารายกรณีฉบับสมบูรณ์ 5 บท (`latex/bsru_thesis_template.tex` → `latex/bsru_thesis_template.pdf`, 89 หน้า):** **Revised Version / Second Release เสร็จสมบูรณ์** — แก้ไขครบทั้งเล่มตามข้อเสนอแนะอาจารย์ที่ปรึกษาและผู้ทรงคุณวุฒิจากการส่งรอบแรกครบทั้ง 16 ประเด็น พร้อมยึดรูปแบบตามคู่มือ มรภ.บ้านสมเด็จเจ้าพระยา และตัวอย่าง `Mrs.`

## คำสั่งสำหรับ AI Agent ทุกตัว
1. **Canonical Entry Points:**
   - อ่าน [agent.md](./agent.md) เป็น Source of Truth หลักของกฎเกณฑ์ ลำดับอำนาจเอกสาร และประวัติโครงการก่อนดำเนินการใด ๆ
   - อ่าน [CURRENT_HANDOFF.md](./CURRENT_HANDOFF.md) เพื่อดูสถานะรอบล่าสุด รายการที่แก้ไขไปแล้ว จุดที่เว้นว่างรอผู้วิจัยเติม และคำสั่งคอมไพล์ปัจจุบัน
2. **Primary Thesis Build Target:**
   - ใช้ `latex/bsru_thesis_template.tex` (คลาส `bsru-thesis.cls` + `metadata.tex` + ฟอนต์ `latex/fonts/THSarabunPSK*.ttf`) เป็นต้นฉบับหลักของเล่ม 5 บท (แทนที่ `thesis_5chapters.tex` เดิม)
   - คอมไพล์ด้วย `xelatex` จำนวน 3 รอบ เพื่อให้สารบัญ สารบัญตาราง และสารบัญภาพตรงหน้า 100%
3. **ห้าม Duplicate Rules:** ไม่คัดลอกหรือสร้างชุดกฎเกณฑ์ซ้ำซ้อนในไฟล์นี้หรือเอกสารอื่น
4. **Authority & Integrity:** ปฏิบัติตามลำดับอำนาจเอกสาร (Authority Hierarchy), กฎความซื่อสัตย์ทางวิชาการ (Research Integrity), และยึดตัวเลข/ผลลัพธ์ตามบทความวิจัยที่ส่งไปแล้ว (`latex/research_article_10pages.tex`) อย่างเคร่งครัด
