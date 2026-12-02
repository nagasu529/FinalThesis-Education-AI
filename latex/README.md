# โครงสร้างเอกสารงานวิจัย LaTeX (LaTeX Research Documents)

โฟลเดอร์นี้รวบรวมเอกสารงานวิจัยฉบับสมบูรณ์ในรูปแบบ **LaTeX (XeLaTeX + TH Sarabun New)** ตามมาตรฐานบัณฑิตวิทยาลัย มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา และรูปแบบวารสารวิชาการ เพื่อให้ง่ายต่อการแก้ไข คล่องตัวในการส่งตรวจ และคอมไพล์เป็นเอกสาร PDF เวกเตอร์ความละเอียดสูง

---

## 1. แผนผังโครงสร้างแฟ้มข้อมูล (Directory Structure)

```text
latex/
├── preamble.tex                 # การตั้งค่าฟอนต์ TH Sarabun New, ระยะขอบกระดาษ, และแพ็กเกจร่วม
├── references.bib               # ฐานข้อมูลบรรณานุกรม BibTeX รวมทุกบทความ
├── compile_all.py               # สคริปต์คอมไพล์เอกสารทั้งหมดเป็น PDF อัตโนมัติ
├── figures/                     # รูปภาพไดอะแกรมวิชาการและภาพหน้าจอระบบจริง (300 DPI)
│   ├── fig_1_1_conceptual_framework.png
│   ├── fig_3_1_system_architecture.png
│   ├── fig_3_2_router_flowchart.png
│   ├── fig_3_3_interaction_sequence.png
│   ├── fig_3_4_student_interface.png
│   ├── fig_3_5_instructor_dashboard.png
│   └── fig_4_1_benchmark_results.png
├── chapters/                    # ไฟล์เนื้อหาแยกรายบท (Modular Source Files)
│   ├── chapter1.tex             # บทที่ 1: บทนำ
│   ├── chapter2.tex             # บทที่ 2: เอกสารและงานวิจัยที่เกี่ยวข้อง
│   ├── chapter3.tex             # บทที่ 3: วิธีดำเนินการวิจัย
│   ├── chapter4.tex             # บทที่ 4: ผลการวิเคราะห์ข้อมูล
│   └── chapter5.tex             # บทที่ 5: สรุป อภิปรายผล และข้อเสนอแนะ
├── thesis_5chapters.tex         # [เล่มเต็ม 5 บท] รายงานวิจัยฉบับสมบูรณ์ (พร้อมสารบัญ/ตาราง/ภาพ)
├── proposal_3chapters.tex       # [เค้าโครง 3 บท] สำหรับส่งอาจารย์ที่ปรึกษาตรวจเสนอเค้าโครง
├── research_article_10pages.tex # [บทความวิชาการ] ความยาวไม่เกิน 10 หน้า (ประมาณ 6–8 หน้า)
├── research_instruments.tex     # [เอกสารเครื่องมือวิจัย] สังเคราะห์และรีวิวเครื่องมือ + ตารางตรวจคุณภาพ
└── standalone_chapter[1-5].tex  # ไฟล์สำหรับคอมไพล์แยกเดี่ยวเฉพาะบทที่ 1, 2, 3, 4 หรือ 5
```

---

## 2. ไฟล์เอกสารหลักและวัตถุประสงค์การใช้งาน

| แฟ้มเอกสาร | ชนิดเอกสาร | วัตถุประสงค์การใช้งาน | ผลลัพธ์ PDF |
|---|---|---|---|
| `thesis_5chapters.tex` | เล่มวิจัย 5 บท | รายงานวิจัยในชั้นเรียนฉบับสมบูรณ์ (CAR Full Report) | `thesis_5chapters.pdf` (~56 หน้า) |
| `proposal_3chapters.tex` | เค้าโครง 3 บท | ส่งอาจารย์ที่ปรึกษาตรวจเค้าโครงวิจัย (Research Proposal) | `proposal_3chapters.pdf` (~37 หน้า) |
| `research_article_10pages.tex` | บทความวิจัย | เสนอบทความวิชาการ/วารสาร ความยาวไม่เกิน 10 หน้า | `research_article_10pages.pdf` (~6 หน้า) |
| `research_instruments.tex` | รีวิวเครื่องมือ | สรุปรายละเอียดเครื่องมือวิจัยและการประเมิน 4 ฉบับ | `research_instruments.pdf` (~5 หน้า) |
| `standalone_chapter1.tex` | บทที่ 1 เดี่ยว | ส่งตรวจเฉพาะบทที่ 1 | `standalone_chapter1.pdf` (~8 หน้า) |
| `standalone_chapter2.tex` | บทที่ 2 เดี่ยว | ส่งตรวจเฉพาะบทที่ 2 | `standalone_chapter2.pdf` |
| `standalone_chapter3.tex` | บทที่ 3 เดี่ยว | ส่งตรวจเฉพาะบทที่ 3 (วิธีวิจัย) | `standalone_chapter3.pdf` |
| `standalone_chapter4.tex` | บทที่ 4 เดี่ยว | ส่งตรวจเฉพาะบทที่ 4 (ผลวิจัย) | `standalone_chapter4.pdf` |
| `standalone_chapter5.tex` | บทที่ 5 เดี่ยว | ส่งตรวจเฉพาะบทที่ 5 (สรุป/อภิปราย) | `standalone_chapter5.pdf` |

---

## 3. วิธีการคอมไพล์ (How to Compile)

### 3.1 คอมไพล์เอกสารทั้งหมดในคำสั่งเดียว
```bash
python3 latex/compile_all.py
```

### 3.2 คอมไพล์เอกสารรายไฟล์ผ่าน Terminal (XeLaTeX)
```bash
cd latex
xelatex -interaction=nonstopmode proposal_3chapters.tex
bibtex proposal_3chapters
xelatex -interaction=nonstopmode proposal_3chapters.tex
```

---

## 4. ข้อดีของการใช้ระบบ LaTeX แบบ Modular ในโครงการนี้

1. **แก้ไขบทใด กระทบเฉพาะไฟล์นั้น:** เมื่อแก้ไขข้อความใน `chapters/chapter3.tex` เอกสารทั้งเล่ม 5 บท, เค้าโครง 3 บท, และบทที่ 3 เดี่ยว จะได้รับการอัปเดตตรงกันทันทีโดยไม่ต้อง Copy-Paste
2. **ระบบการอ้างอิงและบรรณานุกรมอัตโนมัติ:** จัดการแหล่งอ้างอิงผ่าน `references.bib` ตามมาตรฐาน APA 7th Edition
3. **คุณภาพฟอนต์และการจัดหน้าระดับสำนักพิมพ์:** ใช้ฟอนต์ TH Sarabun New ถูกต้องตามระเบียบมหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา
