import os
import re

print("=================================================================")
print("AUDIT: LATEX CHAPTERS 1-5")
print("=================================================================")

for i in range(1, 6):
    ch_path = f"latex/chapters/chapter{i}.tex"
    if not os.path.exists(ch_path):
        print(f"Missing: {ch_path}")
        continue
    with open(ch_path, "r", encoding="utf-8") as f:
        text = f.read()
    
    print(f"\n--- {ch_path} --- ({len(text):,} chars, {len(text.splitlines())} lines)")
    
    # Headings
    headings = re.findall(r"\\(chapter|section|subsection)\*?\{([^}]+)\}", text)
    print(f"  Total headings: {len(headings)}")
    for htype, htitle in headings[:6]:
        print(f"    [{htype}] {htitle}")
    
    # Figures & Tables
    figs = re.findall(r"\\caption\{([^}]+)\}", text)
    print(f"  Captions ({len(figs)}):")
    for c in figs[:4]:
        print(f"    - {c}")
    
    # Suspicious keywords
    keywords = ["จำลอง", "สาธิต", "FakeModel", "ตัวเลขรอยืนยัน", "TODO", "TBD", "แทนที่ด้วย", "สัปดาห์ที่ 10", "ข้อมูลทดลอง"]
    found = {}
    for kw in keywords:
        cnt = text.count(kw)
        if cnt > 0:
            found[kw] = cnt
    if found:
        print(f"  Keywords found: {found}")
        for kw in ["FakeModel", "ตัวเลขรอยืนยัน", "แทนที่ด้วย", "สาธิต", "สัปดาห์ที่ 10"]:
            if kw in found:
                for m in re.finditer(re.escape(kw), text):
                    s = max(0, m.start() - 50)
                    e = min(len(text), m.end() + 50)
                    print(f"    >>> [{kw}]: {text[s:e].replace(chr(10), ' ')}")

print("\n=================================================================")
print("AUDIT: MARKDOWN CHAPTERS 1-5 (doc/02_chapters)")
print("=================================================================")

md_files = [
    "doc/02_chapters/01_CHAPTER_1_DRAFT_v0.2.md",
    "doc/02_chapters/02_CHAPTER_2_DRAFT_v0.2.md",
    "doc/02_chapters/03_CHAPTER_3_DRAFT_v0.3.md",
    "doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md",
    "doc/02_chapters/05_CHAPTER_5_DRAFT_v0.1.md"
]

for ch_path in md_files:
    if not os.path.exists(ch_path):
        print(f"Missing: {ch_path}")
        continue
    with open(ch_path, "r", encoding="utf-8") as f:
        text = f.read()
    
    print(f"\n--- {ch_path} --- ({len(text):,} chars, {len(text.splitlines())} lines)")
    
    # Headings
    headings = re.findall(r"^(#+)\s+(.+)$", text, re.MULTILINE)
    print(f"  Total headings: {len(headings)}")
    for hlevel, htitle in headings[:6]:
        print(f"    {hlevel} {htitle}")
    
    # Suspicious keywords
    keywords = ["จำลอง", "สาธิต", "FakeModel", "ตัวเลขรอยืนยัน", "TODO", "TBD", "แทนที่ด้วย", "สัปดาห์ที่ 10", "ข้อมูลทดลอง"]
    found = {}
    for kw in keywords:
        cnt = text.count(kw)
        if cnt > 0:
            found[kw] = cnt
    if found:
        print(f"  Keywords found: {found}")
        for kw in ["FakeModel", "ตัวเลขรอยืนยัน", "แทนที่ด้วย", "สาธิต", "สัปดาห์ที่ 10"]:
            if kw in found:
                for m in re.finditer(re.escape(kw), text):
                    s = max(0, m.start() - 50)
                    e = min(len(text), m.end() + 50)
                    print(f"    >>> [{kw}]: {text[s:e].replace(chr(10), ' ')}")


print("\n=================================================================")
print("TABLES IN LATEX CHAPTER 4")
print("=================================================================")

with open("latex/chapters/chapter4.tex", "r", encoding="utf-8") as f:
    text = f.read()

import re
matches = re.finditer(r"\\caption\{([^}]+)\}", text)
for i, m in enumerate(matches):
    print(f"  {i+1}. {m.group(1)}")

print("\n=================================================================")
print("TABLES IN MARKDOWN CHAPTER 4")
print("=================================================================")

with open("doc/02_chapters/04_CHAPTER_4_DRAFT_v0.1.md", "r", encoding="utf-8") as f:
    text = f.read()

matches = re.finditer(r"\*\*(ตารางที่\s*4\.\d+[^*]*)\*\*", text)
for i, m in enumerate(matches):
    print(f"  {i+1}. {m.group(1)}")


print("\n=================================================================")
print("CHAPTER 2 HEADINGS AND CONTENT")
print("=================================================================")
with open("latex/chapters/chapter2.tex", "r", encoding="utf-8") as f:
    text = f.read()

import re
matches = re.finditer(r"\\(section|subsection|subsubsection)\*?\{([^}]+)\}", text)
for m in matches:
    print(f"  [{m.group(1)}] {m.group(2)}")


print("\n=================================================================")
print("CHAPTER 5 HEADINGS AND CONTENT")
print("=================================================================")
with open("latex/chapters/chapter5.tex", "r", encoding="utf-8") as f:
    text = f.read()

matches = re.finditer(r"\\(section|subsection|subsubsection)\*?\{([^}]+)\}", text)
for m in matches:
    print(f"  [{m.group(1)}] {m.group(2)}")

print("\nFirst 500 chars of Chapter 5:")
print(text[:500])
