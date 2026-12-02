import re
import subprocess
import os

os.makedirs("latex/chapters", exist_ok=True)
os.makedirs("latex/figures", exist_ok=True)

# -------------------------------------------------------------
# Function to convert markdown chapter to clean LaTeX snippet
# -------------------------------------------------------------
def convert_chapter(md_path, chapter_num, chapter_title):
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()

    # 1. Strip internal checklists and reference sections
    text = re.sub(r"\n##\s+จุดตรวจเพื่อ Lock.*", "", text, flags=re.DOTALL)
    text = re.sub(r"\n##\s+(?:เอกสารอ้างอิง|บรรณานุกรม).*?\n.*", "", text, flags=re.DOTALL)
    text = re.sub(r"\*\*สถานะ:\*\*.*?\n\n", "", text)
    text = re.sub(r"^#\s+บทที่\s+\d+.*?\n+", "", text)
    text = re.sub(r"^#\s+.*?\n+", "", text)

    # 2. Handle Chapter-specific figures
    if chapter_num == 1:
        fig1_latex = (
            "\n\n\\begin{figure}[H]\n\\centering\n"
            "\\includegraphics[width=0.85\\textwidth]{figures/fig_1_1_conceptual_framework.png}\n"
            "\\caption{กรอบแนวคิดการวิจัย (Research Conceptual Framework)}\n"
            "\\label{fig:1_1}\n\\end{figure}\n\n"
        )
        if "## นิยามศัพท์เฉพาะ" in text:
            text = text.replace("## นิยามศัพท์เฉพาะ", fig1_latex + "## นิยามศัพท์เฉพาะ")
        else:
            text += fig1_latex

    elif chapter_num == 3:
        # Replace Mermaid 3.1
        text = re.sub(
            r"```mermaid\s*\ngraph\s+(?:TD|TB).*?```\s*\n\*\*ภาพที่ 3.1[^\n]*\*\*",
            "\\\\begin{figure}[H]\\n\\\\centering\\n\\\\includegraphics[width=0.92\\\\textwidth]{figures/fig_3_1_system_architecture.png}\\n\\\\caption{สถาปัตยกรรมระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (AI Persona Classroom Architecture)}\\n\\\\label{fig:3_1}\\n\\\\end{figure}",
            text, flags=re.DOTALL
        )
        # Replace Mermaid 3.2
        text = re.sub(
            r"```mermaid\s*\nflowchart\s+TD.*?```\s*\n\*\*ภาพที่ 3.2[^\n]*\*\*",
            "\\\\begin{figure}[H]\\n\\\\centering\\n\\\\includegraphics[width=0.85\\\\textwidth]{figures/fig_3_2_router_flowchart.png}\\n\\\\caption{ผังการทำงานของระบบจัดสรรบทบาทแบบกำหนดผลลัพธ์แน่นอน (Deterministic Persona Routing Flowchart)}\\n\\\\label{fig:3_2}\\n\\\\end{figure}",
            text, flags=re.DOTALL
        )
        # Replace Mermaid 3.3
        text = re.sub(
            r"```mermaid\s*\nsequenceDiagram.*?```\s*\n\*\*ภาพที่ 3.3[^\n]*\*\*",
            "\\\\begin{figure}[H]\\n\\\\centering\\n\\\\includegraphics[width=0.88\\\\textwidth]{figures/fig_3_3_interaction_sequence.png}\\n\\\\caption{แผนภาพลำดับการสนทนาและการควบคุมความปลอดภัย (Guarded Turn-by-Turn Sequence)}\\n\\\\label{fig:3_3}\\n\\\\end{figure}",
            text, flags=re.DOTALL
        )
        # Replace Fig 3.4
        text = re.sub(
            r"!\[ภาพที่ 3.4.*?\]\(figures/fig_3_4_student_interface\.png\)\s*\n\*\*ภาพที่ 3.4[^\n]*\*\*",
            "\\\\begin{figure}[H]\\n\\\\centering\\n\\\\includegraphics[width=0.85\\\\textwidth]{figures/fig_3_4_student_interface.png}\\n\\\\caption{ส่วนต่อประสานผู้เรียนสำหรับจำลองการแก้ปัญหาฮาร์ดแวร์และเครือข่าย (Student Web Interface)}\\n\\\\label{fig:3_4}\\n\\\\end{figure}",
            text
        )
        # Replace Fig 3.5
        text = re.sub(
            r"!\[ภาพที่ 3.5.*?\]\(figures/fig_3_5_instructor_dashboard\.png\)\s*\n\*\*ภาพที่ 3.5[^\n]*\*\*",
            "\\\\begin{figure}[H]\\n\\\\centering\\n\\\\includegraphics[width=0.85\\\\textwidth]{figures/fig_3_5_instructor_dashboard.png}\\n\\\\caption{แผงควบคุมและติดตามผลแบบทันเวลาสำหรับผู้สอน (Instructor Monitoring Dashboard)}\\n\\\\label{fig:3_5}\\n\\\\end{figure}",
            text
        )

    elif chapter_num == 4:
        # Replace Fig 4.1
        text = re.sub(
            r"!\[ภาพที่ 4.1.*?\]\(figures/fig_4_1_benchmark_results\.png\)\s*\n\*\*ภาพที่ 4.1[^\n]*\*\*",
            "\\\\begin{figure}[H]\\n\\\\centering\\n\\\\includegraphics[width=0.85\\\\textwidth]{figures/fig_4_1_benchmark_results.png}\\n\\\\caption{แผนภูมิผลการทดสอบระบบอัตโนมัติและเกณฑ์มาตรฐาน 9 สถานการณ์ (Verification \\& Gate B Benchmark)}\\n\\\\label{fig:4_1}\\n\\\\end{figure}",
            text
        )

    # Convert with pandoc
    cmd = [
        "/Users/nagasu/miniforge3/bin/pandoc",
        "-f", "markdown+raw_tex",
        "-t", "latex",
        "--wrap=none"
    ]
    res = subprocess.run(cmd, input=text, text=True, capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(f"Pandoc error in chapter {chapter_num}: {res.stderr}")

    latex_out = res.stdout

    # Clean top headings
    latex_out = re.sub(r"\\section\{บทนำ\}\s*\\label\{.*?\}", "", latex_out)
    latex_out = re.sub(r"\\section\{เอกสารและงานวิจัยที่เกี่ยวข้อง\}\s*\\label\{.*?\}", "", latex_out)
    latex_out = re.sub(r"\\section\{วิธีดำเนินการวิจัย\}\s*\\label\{.*?\}", "", latex_out)
    latex_out = re.sub(r"\\section\{ผลการวิเคราะห์ข้อมูล\}\s*\\label\{.*?\}", "", latex_out)
    latex_out = re.sub(r"\\section\{สรุป อภิปรายผล และข้อเสนอแนะ\}\s*\\label\{.*?\}", "", latex_out)

    # Shift heading levels if needed: \section -> \section, \subsection -> \subsection (Pandoc produces \section for ##, \subsection for ###)
    
    # Prepend \chapter
    chapter_latex = f"\\chapter{{{chapter_title}}}\n\\label{{ch:{chapter_num}}}\n\n" + latex_out.strip() + "\n"

    out_path = f"latex/chapters/chapter{chapter_num}.tex"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(chapter_latex)
    print(f"Generated {out_path} ({len(chapter_latex)} chars)")

convert_chapter("doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md", 1, "บทนำ")
convert_chapter("doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md", 2, "เอกสารและงานวิจัยที่เกี่ยวข้อง")
convert_chapter("doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md", 3, "วิธีดำเนินการวิจัย")
convert_chapter("doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md", 4, "ผลการวิเคราะห์ข้อมูล")
convert_chapter("doc/02_chapters/05_CHAPTER_5_DRAFT_v0.1.md", 5, "สรุป อภิปรายผล และข้อเสนอแนะ")
print("All chapters successfully converted!")
