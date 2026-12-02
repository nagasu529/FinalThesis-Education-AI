"""Script to assemble unified 5-chapter research report and generate docx using Pandoc."""

import os
import re
import subprocess

PROJECT_ROOT = "/Users/nagasu/AI-WorkingSpace/FullThesisResearch"
os.chdir(PROJECT_ROOT)

ch1_file = "doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md"
ch2_file = "doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md"
ch3_file = "doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md"
ch4_file = "doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md"
ch5_file = "doc/02_chapters/05_CHAPTER_5_DRAFT_v0.1.md"

with open(ch1_file, "r", encoding="utf-8") as f:
    ch1_raw = f.read()

with open(ch2_file, "r", encoding="utf-8") as f:
    ch2_raw = f.read()

with open(ch3_file, "r", encoding="utf-8") as f:
    ch3_raw = f.read()

with open(ch4_file, "r", encoding="utf-8") as f:
    ch4_raw = f.read()

with open(ch5_file, "r", encoding="utf-8") as f:
    ch5_raw = f.read()

# ---------------------------------------------------------
# Helper to extract and strip references and checklist items
# ---------------------------------------------------------
def extract_and_strip_refs(text):
    # Remove any internal checklist sections (## จุดตรวจเพื่อ Lock...)
    text = re.sub(r"\n##\s+จุดตรวจเพื่อ Lock.*", "", text, flags=re.DOTALL)
    
    ref_match = re.search(r"\n##\s+(?:เอกสารอ้างอิง|บรรณานุกรม).*?\n(.*)", text, re.DOTALL)
    if ref_match:
        refs_text = ref_match.group(1).strip()
        body_text = text[:ref_match.start()].strip()
        return body_text, refs_text
    return text.strip(), ""

ch1_body, ch1_refs = extract_and_strip_refs(ch1_raw)
ch2_body, ch2_refs = extract_and_strip_refs(ch2_raw)
ch3_body, ch3_refs = extract_and_strip_refs(ch3_raw)
ch4_body, ch4_refs = extract_and_strip_refs(ch4_raw)
ch5_body, ch5_refs = extract_and_strip_refs(ch5_raw)

# ---------------------------------------------------------
# Process Chapter 1:
# Insert Conceptual Framework image if not present
# ---------------------------------------------------------
if "fig_1_1_conceptual_framework.png" not in ch1_body:
    fig1_snippet = (
        "\n\n![ภาพที่ 1.1 กรอบแนวคิดการวิจัย (Research Conceptual Framework)]"
        "(doc/02_chapters/figures/fig_1_1_conceptual_framework.png)\n\n"
        "**ภาพที่ 1.1 กรอบแนวคิดการวิจัย (Research Conceptual Framework)**\n\n"
    )
    if "## นิยามศัพท์เฉพาะ" in ch1_body:
        ch1_body = ch1_body.replace("## นิยามศัพท์เฉพาะ", fig1_snippet + "## นิยามศัพท์เฉพาะ")
    else:
        ch1_body += fig1_snippet

# ---------------------------------------------------------
# Process Chapter 2:
# Clean status markers
# ---------------------------------------------------------
ch2_body = re.sub(r"\*\*สถานะ:\*\*.*?\n\n", "", ch2_body)

# ---------------------------------------------------------
# Process Chapter 3:
# Replace Mermaid blocks with high-res images
# ---------------------------------------------------------
# Replace Architecture mermaid
ch3_body = re.sub(
    r"```mermaid\s*\ngraph\s+(?:TD|TB).*?```\s*\n\*\*ภาพที่ 3.1[^\n]*\*\*",
    "![ภาพที่ 3.1 สถาปัตยกรรมระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (AI Persona Classroom Architecture)](doc/02_chapters/figures/fig_3_1_system_architecture.png)\n\n**ภาพที่ 3.1 สถาปัตยกรรมระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (AI Persona Classroom Architecture)**",
    ch3_body,
    flags=re.DOTALL
)

# Replace Router flowchart mermaid
ch3_body = re.sub(
    r"```mermaid\s*\nflowchart\s+TD.*?```\s*\n\*\*ภาพที่ 3.2[^\n]*\*\*",
    "![ภาพที่ 3.2 ผังการทำงานของระบบจัดสรรบทบาทแบบกำหนดผลลัพธ์แน่นอน (Deterministic Persona Routing Flowchart)](doc/02_chapters/figures/fig_3_2_router_flowchart.png)\n\n**ภาพที่ 3.2 ผังการทำงานของระบบจัดสรรบทบาทแบบกำหนดผลลัพธ์แน่นอน (Deterministic Persona Routing Flowchart)**",
    ch3_body,
    flags=re.DOTALL
)

# Replace Sequence diagram mermaid
ch3_body = re.sub(
    r"```mermaid\s*\nsequenceDiagram.*?```\s*\n\*\*ภาพที่ 3.3[^\n]*\*\*",
    "![ภาพที่ 3.3 แผนภาพลำดับการสนทนาและการควบคุมความปลอดภัย (Guarded Turn-by-Turn Sequence)](doc/02_chapters/figures/fig_3_3_interaction_sequence.png)\n\n**ภาพที่ 3.3 แผนภาพลำดับการสนทนาและการควบคุมความปลอดภัย (Guarded Turn-by-Turn Sequence)**",
    ch3_body,
    flags=re.DOTALL
)

# Update figure paths in Chapter 3 & 4
ch3_body = ch3_body.replace("](figures/", "](doc/02_chapters/figures/")
ch4_body = ch4_body.replace("](figures/", "](doc/02_chapters/figures/")

# ---------------------------------------------------------
# Process Consolidated References (บรรณานุกรม)
# ---------------------------------------------------------
all_refs_raw = ch1_refs + "\n\n" + ch2_refs + "\n\n" + ch3_refs + "\n\n" + ch4_refs + "\n\n" + ch5_refs
ref_entries = set()
for block in all_refs_raw.split("\n\n"):
    cleaned = block.strip()
    if cleaned and not cleaned.startswith("#") and len(cleaned) > 10:
        ref_entries.add(cleaned)

def normalize_ref_key(ref):
    m = re.match(r"^([^,(]+).*?\((\d{4})\)", ref)
    if m:
        author = re.sub(r"[^a-zA-Z\u0E00-\u0E7F]", "", m.group(1)).lower()[:15]
        year = m.group(2)
        return f"{author}_{year}"
    return re.sub(r"[^a-zA-Z\u0E00-\u0E7F0-9]", "", ref[:30]).lower()

deduped_refs = {}
for r in ref_entries:
    key = normalize_ref_key(r)
    if key not in deduped_refs or len(r) > len(deduped_refs[key]):
        deduped_refs[key] = r

final_ref_list = list(deduped_refs.values())
thai_refs = sorted([r for r in final_ref_list if re.search(r"[\u0E00-\u0E7F]", r[:20])])
eng_refs = sorted([r for r in final_ref_list if not re.search(r"[\u0E00-\u0E7F]", r[:20])])

consolidated_bibliography = "# บรรณานุกรม\n\n"
for r in thai_refs:
    consolidated_bibliography += f"{r}\n\n"
for r in eng_refs:
    consolidated_bibliography += f"{r}\n\n"

# ---------------------------------------------------------
# Front Matter Header (Matching Thesis Standard)
# ---------------------------------------------------------
title_header = (
    "# การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท\n\n"
    "**รายงานวิจัยในชั้นเรียนฉบับสมบูรณ์ 5 บท (Classroom Action Research Report - Chapters 1–5)**\n\n"
    "**รายวิชา:** ED 28203 ฮาร์ดแวร์คอมพิวเตอร์ ระบบปฏิบัติการและเครือข่าย  \n"
    "**หลักสูตร:** ครุศาสตรบัณฑิต สาขาวิชาคอมพิวเตอร์ศึกษา คณะครุศาสตร์ มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา  \n"
    "**ปีการศึกษา:** ภาคการศึกษาที่ 1 ปีการศึกษา 2569  \n\n"
    "**ผู้วิจัย:** กิตติ เชี่ยวชาญ (Kitti Chiewchan)  \n"
    "**อาจารย์ที่ปรึกษา:** อาจารย์ ดร.ธนภัทร จันทร์เจริญ (Dr. Tanaput Chancharoen)  \n\n"
    "---\n\n"
)

# ---------------------------------------------------------
# Assemble Complete Markdown
# ---------------------------------------------------------
unified_md = (
    title_header +
    ch1_body + "\n\n---\n\n" +
    ch2_body + "\n\n---\n\n" +
    ch3_body + "\n\n---\n\n" +
    ch4_body + "\n\n---\n\n" +
    ch5_body + "\n\n---\n\n" +
    consolidated_bibliography
)

unified_path = "scratch/AI_PERSONA_RESEARCH_CHAPTERS_1-5_UNIFIED.md"
with open(unified_path, "w", encoding="utf-8") as f:
    f.write(unified_md)

print(f"Generated unified markdown: {unified_path} (length: {len(unified_md)} chars)")

# ---------------------------------------------------------
# Compile to DOCX via Pandoc
# ---------------------------------------------------------
output_docx = "doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-5_SUBMISSION_DRAFT_v0.1.docx"
ref_docx = "doc/02_chapters/AI_PERSONA_RESEARCH_CHAPTERS_1-3_SUBMISSION_DRAFT_v0.3.docx"

pandoc_cmd = [
    "/Users/nagasu/miniforge3/bin/pandoc",
    unified_path,
    "-f", "markdown",
    "-t", "docx",
    f"--reference-doc={ref_docx}",
    "-o", output_docx
]

print("Running pandoc compilation...")
res = subprocess.run(pandoc_cmd, capture_output=True, text=True)
if res.returncode == 0:
    print(f"SUCCESS: Generated {output_docx}")
    file_size = os.path.getsize(output_docx)
    print(f"Output docx size: {file_size:,} bytes")
else:
    print(f"ERROR: Pandoc exited with code {res.returncode}")
    print("STDOUT:", res.stdout)
    print("STDERR:", res.stderr)
