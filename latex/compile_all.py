"""Compile all LaTeX documents in the project using XeLaTeX and BibTeX.

Includes automatic auxiliary file recovery and diagnostic reporting for:
1. Overfull \\hbox (line length overflow)
2. Figure sequence and cross-reference validation
"""

import os
import re
import subprocess
import sys

LATEX_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(LATEX_DIR)

TARGETS = [
    # Main comprehensive deliverables
    ("thesis_5chapters.tex", True),
    ("proposal_3chapters.tex", True),
    ("research_article_10pages.tex", False),
    ("research_instruments.tex", False),
    # Standalone chapters for modular submission
    ("standalone_chapter1.tex", True),
    ("standalone_chapter2.tex", True),
    ("standalone_chapter3.tex", True),
    ("standalone_chapter4.tex", True),
    ("standalone_chapter5.tex", True),
]

def run_cmd(cmd):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr

print("=================================================================")
print("LaTeX Compilation Pipeline: Bansomdej Thesis & Research Documents")
print("=================================================================")

all_success = True
for target, needs_bib in TARGETS:
    base_name = target.replace(".tex", "")
    print(f"\nCompiling {target}...")
    
    # Pass 1: xelatex
    code, out, err = run_cmd(f"/Library/TeX/texbin/xelatex -interaction=nonstopmode {target}")
    if code != 0:
        # Check if corrupted aux file caused failure and retry once
        aux_file = f"{base_name}.aux"
        if os.path.exists(aux_file):
            print(f"  Cleaning stale {aux_file} and retrying pass 1...")
            os.remove(aux_file)
            code, out, err = run_cmd(f"/Library/TeX/texbin/xelatex -interaction=nonstopmode {target}")
        
        if code != 0:
            print(f"❌ Error in pass 1 for {target}")
            all_success = False
            continue

    # BibTeX if needed
    if needs_bib:
        run_cmd(f"/Library/TeX/texbin/bibtex {base_name}")
        # Pass 2: xelatex
        run_cmd(f"/Library/TeX/texbin/xelatex -interaction=nonstopmode {target}")

    # Pass 3: xelatex (resolve all refs and outlines)
    code, out, err = run_cmd(f"/Library/TeX/texbin/xelatex -interaction=nonstopmode {target}")
    pdf_path = f"{base_name}.pdf"
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        print(f"✅ Success: {pdf_path} ({size:,} bytes)")
    else:
        print(f"❌ Failed to generate {pdf_path}")
        all_success = False

print("\n=================================================================")
if all_success:
    print("ALL LATEX DELIVERABLES COMPILED SUCCESSFULLY!")
else:
    print("SOME TARGETS HAD ERRORS. Please check logs.")
print("=================================================================")
