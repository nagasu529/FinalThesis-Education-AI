"""Systematically update title, target cohort phrase, and research objectives across thesis files."""

import re
from pathlib import Path

PROJECT_ROOT = Path("/Users/nagasu/AI-WorkingSpace/FullThesisResearch")

OLD_TITLE_1 = "การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท"
OLD_TITLE_2 = "การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 คณะครุศาสตร์ \n    โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท"
OLD_TITLE_3 = "การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย\\\n    ของนักศึกษาครุศาสตร์ โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท"

NEW_TITLE = "การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท"

FILES_TO_UPDATE = [
    # LaTeX master & chapters
    PROJECT_ROOT / "latex" / "thesis_5chapters.tex",
    PROJECT_ROOT / "latex" / "proposal_3chapters.tex",
    PROJECT_ROOT / "latex" / "research_instruments.tex",
    PROJECT_ROOT / "latex" / "chapters" / "chapter1.tex",
    PROJECT_ROOT / "latex" / "chapters" / "chapter2.tex",
    PROJECT_ROOT / "latex" / "chapters" / "chapter3.tex",
    PROJECT_ROOT / "latex" / "chapters" / "chapter4.tex",
    PROJECT_ROOT / "latex" / "chapters" / "chapter5.tex",
    # Markdown chapters
    PROJECT_ROOT / "doc" / "02_chapters" / "01_CHAPTER_1_DRAFT_v0.2.md",
    PROJECT_ROOT / "doc" / "02_chapters" / "02_CHAPTER_2_DRAFT_v0.2.md",
    PROJECT_ROOT / "doc" / "02_chapters" / "03_CHAPTER_3_DRAFT_v0.3.md",
    PROJECT_ROOT / "doc" / "02_chapters" / "04_CHAPTER_4_DRAFT_v0.1.md",
    PROJECT_ROOT / "doc" / "02_chapters" / "05_CHAPTER_5_DRAFT_v0.1.md",
]

for file_path in FILES_TO_UPDATE:
    if not file_path.is_file():
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Replace Title variations
    content = content.replace("นักศึกษาชั้นปีที่ 2 คณะครุศาสตร์", "นักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา")
    content = content.replace("นักศึกษาชั้นปีที่ 2 สาขาวิชาคอมพิวเตอร์ศึกษา", "นักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา")
    content = content.replace("นักศึกษาครุศาสตร์", "นักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา")
    
    # Update Author & Affiliation if placeholder present
    if "ผู้วิจัย: [ชื่อ-นามสกุลผู้วิจัย]" in content:
        content = content.replace("ผู้วิจัย: [ชื่อ-นามสกุลผู้วิจัย] \\quad อาจารย์ที่ปรึกษา: [ชื่อ-นามสกุลอาจารย์ที่ปรึกษา]",
                                  "ผู้วิจัย: กิตติ เชี่ยวชาญ \\quad อาจารย์ที่ปรึกษา: อาจารย์ ดร.ธนภัทร จันทร์เจริญ")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated title & cohort phrases in: {file_path.name}")

print("Batch title & cohort update complete!")
