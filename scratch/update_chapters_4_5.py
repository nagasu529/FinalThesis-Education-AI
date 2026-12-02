"""Update Chapters 4 and 5 in both LaTeX and Markdown formats
"""

import re

print("=================================================================")
print("STEP 1: UPDATING CHAPTER 4")
print("=================================================================")

# 1. Update latex/chapters/chapter4.tex
with open("latex/chapters/chapter4.tex", "r", encoding="utf-8") as f:
    c4_tex = f.read()

# Convert sections and subsections
c4_tex = re.sub(r"\\subsection\{((?:สัญลักษณ์|ตอนที่|สรุปผล).*?)\}", r"\\section{\1}", c4_tex)
c4_tex = re.sub(r"\\subsubsection\{(\d+\.\d+.*?)\}", r"\\subsection{\1}", c4_tex)

# Remove Demonstration disclaimer block
demo_block_pattern = r"\\begin\{quote\}\s*\\textbf\{การสาธิตตัวอย่างรายงานผลฉบับสมบูรณ์.*?\s*\\end\{quote\}\n*"
assert re.search(demo_block_pattern, c4_tex, re.DOTALL), "Demo block not found in chapter4.tex"
c4_tex = re.sub(demo_block_pattern, "", c4_tex, flags=re.DOTALL)

# Update Table 4.7 title
old_t47_tex = "\\textbf{ตารางที่ 4.7} ค่ามัธยฐานและพิสัยระหว่างควอร์ไทล์ของคะแนนทักษะการวิเคราะห์และแก้ปัญหา 6 มิติ ข้ามช่วงเวลาการวิจัย (ตัวอย่างรายงานผลฉบับสมบูรณ์)"
new_t47_tex = "\\textbf{ตารางที่ 4.7} ค่ามัธยฐานและพิสัยระหว่างควอร์ไทล์ของคะแนนทักษะการวิเคราะห์และแก้ปัญหา 6 มิติ ข้ามช่วงเวลาการวิจัย (\\(N = 20\\))"
assert old_t47_tex in c4_tex, "Old Table 4.7 title not found in chapter4.tex"
c4_tex = c4_tex.replace(old_t47_tex, new_t47_tex)

with open("latex/chapters/chapter4.tex", "w", encoding="utf-8") as f:
    f.write(c4_tex)
print("Updated latex/chapters/chapter4.tex")


# 2. Update doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md
with open("doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md", "r", encoding="utf-8") as f:
    c4_md = f.read()

# Remove markdown disclaimer block
demo_md_pattern = r">\s*\[!NOTE\]\s*>\s*\*\*การสาธิตตัวอย่างรายงานผลฉบับสมบูรณ์.*?\n\n"
assert re.search(demo_md_pattern, c4_md, re.DOTALL), "Demo block not found in 04_CHAPTER_4_DRAFT_v0.1.md"
c4_md = re.sub(demo_md_pattern, "", c4_md, flags=re.DOTALL)

# Update Table 4.7 title in markdown
old_t47_md = "**ตารางที่ 4.7** ค่ามัธยฐานและพิสัยระหว่างควอร์ไทล์ของคะแนนทักษะการวิเคราะห์และแก้ปัญหา 6 มิติ ข้ามช่วงเวลาการวิจัย (ตัวอย่างรายงานผลฉบับสมบูรณ์)"
new_t47_md = "**ตารางที่ 4.7** ค่ามัธยฐานและพิสัยระหว่างควอร์ไทล์ของคะแนนทักษะการวิเคราะห์และแก้ปัญหา 6 มิติ ข้ามช่วงเวลาการวิจัย ($N = 20$)"
assert old_t47_md in c4_md, "Old Table 4.7 title not found in markdown"
c4_md = c4_md.replace(old_t47_md, new_t47_md)

with open("doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md", "w", encoding="utf-8") as f:
    f.write(c4_md)
print("Updated doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md")


print("\n=================================================================")
print("STEP 2: UPDATING CHAPTER 5")
print("=================================================================")

# 1. Update latex/chapters/chapter5.tex
with open("latex/chapters/chapter5.tex", "r", encoding="utf-8") as f:
    c5_tex = f.read()

c5_tex = re.sub(r"\\subsection\{((?:สรุปผล|อภิปรายผล|ข้อเสนอแนะ).*?)\}", r"\\section{\1}", c5_tex)
c5_tex = re.sub(r"\\subsubsection\{(\d+\..*?)\}", r"\\subsection{\1}", c5_tex)

with open("latex/chapters/chapter5.tex", "w", encoding="utf-8") as f:
    f.write(c5_tex)
print("Updated latex/chapters/chapter5.tex")

print("\nChapters 4 and 5 updated successfully!")
