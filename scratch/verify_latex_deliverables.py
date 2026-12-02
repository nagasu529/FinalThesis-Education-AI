"""Detailed verification of LaTeX compilation, Overfull \\hbox, and Figure Sequences."""

import os
import re

LOGS = [
    ("thesis_5chapters", "รายงานวิจัย 5 บทฉบับเต็ม"),
    ("proposal_3chapters", "เค้าโครงวิจัย 3 บทสำหรับส่ง อ.ที่ปรึกษา"),
    ("research_article_10pages", "บทความวิจัยความยาวไม่เกิน 10 หน้า"),
    ("research_instruments", "เอกสารสังเคราะห์และรีวิวเครื่องมือวิจัย"),
    ("standalone_chapter1", "บทที่ 1 เดี่ยว"),
    ("standalone_chapter2", "บทที่ 2 เดี่ยว"),
    ("standalone_chapter3", "บทที่ 3 เดี่ยว"),
    ("standalone_chapter4", "บทที่ 4 เดี่ยว"),
    ("standalone_chapter5", "บทที่ 5 เดี่ยว"),
]

print("=================================================================")
print("Verification of Compilation, Overfull \\hbox, and Figure Sequences")
print("=================================================================")

for base, desc in LOGS:
    log_path = f"latex/{base}.log"
    pdf_path = f"latex/{base}.pdf"
    
    print(f"\n📄 {desc} (`{base}.tex` -> `{base}.pdf`)")
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        print(f"  • สถานะ PDF: สำเร็จ ({size:,} ไบต์)")
    else:
        print("  • สถานะ PDF: ❌ ไม่พบไฟล์")
        continue

    if not os.path.exists(log_path):
        print("  • Log: ไม่พบไฟล์")
        continue

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        log_text = f.read()

    # Pages
    page_match = re.search(r"Output written on \S+ \((\d+) pages", log_text)
    pages = page_match.group(1) if page_match else "N/A"
    print(f"  • จำนวนหน้าทั้งหมด: {pages} หน้า")

    # Overfull \hbox
    overfulls = re.findall(r"Overfull \\hbox \(([0-9.]+pt too wide)\)", log_text)
    print(f"  • Overfull \\hbox (ข้อความล้นขอบบรรทัด): {len(overfulls)} จุด")
    if overfulls:
        widest = sorted(overfulls, key=lambda x: float(x.replace("pt too wide", "")), reverse=True)[:3]
        print(f"    (จุดที่กว้างที่สุด: {', '.join(widest)})")

    # Duplicate labels
    multi_labels = re.findall(r"LaTeX Warning: Label `([^`]+)\x27 multiply defined", log_text)
    if multi_labels:
        print(f"  • Duplicate labels: ⚠️ พบ {len(multi_labels)} รายการ -> {set(multi_labels)}")
    else:
        print("  • Duplicate labels: ✅ ไม่มี (0 รายการ)")

    # Undefined references
    undef_refs = re.findall(r"LaTeX Warning: Reference `([^`]+)\x27 on page \d+ undefined", log_text)
    if undef_refs:
        print(f"  • Undefined references: ⚠️ พบ {len(undef_refs)} รายการ -> {set(undef_refs)}")
    else:
        print("  • Undefined references: ✅ ไม่มี (0 รายการ)")

print("\n=================================================================")
print("Figure Sequence Verification across Master Thesis Document:")
print("=================================================================")

with open("latex/thesis_5chapters.log", "r", encoding="utf-8", errors="ignore") as f:
    thesis_log = f.read()

# Extract figure captions or numbers from thesis aux if exists
aux_path = "latex/thesis_5chapters.aux"
if os.path.exists(aux_path):
    with open(aux_path, "r", encoding="utf-8", errors="ignore") as f:
        aux_text = f.read()
    
    fig_labels = re.findall(r"\\newlabel\{([^}]+)\}\{\{([0-9.]+)\}\{\d+\}\{([^}]+)\}\{figure\.", aux_text)
    print(f"Found {len(fig_labels)} figures in thesis_5chapters:")
    for lab, num, cap in fig_labels:
        print(f"  - ภาพที่ {num}: {cap[:50]}... (Label: {lab})")

print("\nFigure Sequence in research_article_10pages.aux:")
art_aux = "latex/research_article_10pages.aux"
if os.path.exists(art_aux):
    with open(art_aux, "r", encoding="utf-8", errors="ignore") as f:
        aux_text = f.read()
    fig_labels = re.findall(r"\\newlabel\{([^}]+)\}\{\{([0-9.]+)\}\{\d+\}\{([^}]+)\}\{figure\.", aux_text)
    print(f"Found {len(fig_labels)} figures in research_article_10pages:")
    for lab, num, cap in fig_labels:
        print(f"  - ภาพที่ {num}: {cap[:50]}... (Label: {lab})")
