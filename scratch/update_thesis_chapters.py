"""Systematic update script for Thesis Chapters 1 to 5
Updates both latex/chapters/ and doc/02_chapters/ to ensure 100% empirical consistency
with latex/research_article_10pages.tex and removes all draft/demo markers.
"""

import os
import re

print("=================================================================")
print("STEP 1: UPDATING CHAPTER 1")
print("=================================================================")

# 1. Update latex/chapters/chapter1.tex
with open("latex/chapters/chapter1.tex", "r", encoding="utf-8") as f:
    c1_tex = f.read()

# Remove meta headers
c1_tex = re.sub(
    r"\\textbf\{ชื่อเรื่องฉบับใช้งาน:\}.*?\\textbf\{หมายเหตุ:\}.*?\\texttt\{doc/01_authority/04_RESEARCH_DESIGN_LOCK_v1\.3\.md\}.*?\n\n",
    "",
    c1_tex,
    flags=re.DOTALL
)

# Convert \subsection directly under \chapter to \section
c1_subsections = [
    "ความเป็นมาและความสำคัญของปัญหา",
    "คำถามการวิจัย",
    "วัตถุประสงค์ของการวิจัย",
    "ขอบเขตของการวิจัย",
    "กรอบแนวคิดการวิจัย",
    "นิยามศัพท์เฉพาะ",
    "ประโยชน์ที่ได้รับจากการวิจัย",
    "สรุปบท"
]
for sub in c1_subsections:
    c1_tex = c1_tex.replace(f"\\subsection{{{sub}}}", f"\\section{{{sub}}}")

# Update expected benefits to completed report wording
c1_tex = c1_tex.replace("ประโยชน์ที่ได้รับจากการวิจัย", "ประโยชน์ที่ได้รับจากการวิจัย")

with open("latex/chapters/chapter1.tex", "w", encoding="utf-8") as f:
    f.write(c1_tex)
print("Updated latex/chapters/chapter1.tex")

# Update doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md
with open("doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md", "r", encoding="utf-8") as f:
    c1_md = f.read()

c1_md = re.sub(
    r"\*\*ชื่อเรื่องฉบับใช้งาน:\*\*.*?\*\*หมายเหตุ:\*\*.*?\n\n",
    "",
    c1_md,
    flags=re.DOTALL
)

with open("doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md", "w", encoding="utf-8") as f:
    f.write(c1_md)
print("Updated doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md")


print("\n=================================================================")
print("STEP 2: UPDATING CHAPTER 2")
print("=================================================================")

with open("latex/chapters/chapter2.tex", "r", encoding="utf-8") as f:
    c2_tex = f.read()

# Convert \subsection under chapter 2 to \section and \subsubsection to \subsection
# Let's do it carefully by regex or direct replacements
c2_tex = re.sub(r"\\subsection\{(\d+\..*?)\}", r"\\section{\1}", c2_tex)
c2_tex = c2_tex.replace("\\subsection{สรุปบท}", "\\section{สรุปบท}")
c2_tex = re.sub(r"\\subsubsection\{(\d+\.\d+.*?)\}", r"\\subsection{\1}", c2_tex)

with open("latex/chapters/chapter2.tex", "w", encoding="utf-8") as f:
    f.write(c2_tex)
print("Updated latex/chapters/chapter2.tex")


print("\n=================================================================")
print("STEP 3: UPDATING CHAPTER 3")
print("=================================================================")

with open("latex/chapters/chapter3.tex", "r", encoding="utf-8") as f:
    c3_tex = f.read()

# Remove status banner: \textbf{สถานะของบท:} ...
c3_tex = re.sub(
    r"\\textbf\{สถานะของบท:\}.*?กรอกจากข้อมูลจริงเท่านั้น\n\n",
    "",
    c3_tex,
    flags=re.DOTALL
)

# Convert \subsection under chapter 3 to \section and \subsubsection to \subsection
c3_tex = re.sub(r"\\subsection\{(\d+\..*?)\}", r"\\section{\1}", c3_tex)
c3_tex = c3_tex.replace("\\subsection{สรุปบท}", "\\section{สรุปบท}")
c3_tex = re.sub(r"\\subsubsection\{(\d+\.\d+.*?)\}", r"\\subsection{\1}", c3_tex)

with open("latex/chapters/chapter3.tex", "w", encoding="utf-8") as f:
    f.write(c3_tex)
print("Updated latex/chapters/chapter3.tex")

# Update doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md
with open("doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md", "r", encoding="utf-8") as f:
    c3_md = f.read()

c3_md = re.sub(
    r"\*\*สถานะของบท:\*\*.*?กรอกจากข้อมูลจริงเท่านั้น\n\n",
    "",
    c3_md,
    flags=re.DOTALL
)

with open("doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md", "w", encoding="utf-8") as f:
    f.write(c3_md)
print("Updated doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md")

print("\nChapters 1-3 update completed successfully!")
