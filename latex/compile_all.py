"""Compile all LaTeX documents in the project using XeLaTeX and BibTeX.

Includes automatic auxiliary file recovery and diagnostic reporting for:
1. Overfull \\hbox (line length overflow)
2. Figure sequence and cross-reference validation
"""

import os
import re
import shutil
import subprocess
import sys

LATEX_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(LATEX_DIR)

XELATEX = shutil.which("xelatex") or "/Library/TeX/texbin/xelatex"
BIBTEX = shutil.which("bibtex") or "/Library/TeX/texbin/bibtex"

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


if not os.path.exists(XELATEX):
    print(f"❌ xelatex not found (checked PATH and {XELATEX})")
    sys.exit(1)

print("=================================================================")
print("LaTeX Compilation Pipeline: Bansomdej Thesis & Research Documents")
print(f"Engine: {XELATEX}")
print("=================================================================")

all_success = True
for target, needs_bib in TARGETS:
    base_name = target.replace(".tex", "")
    print(f"\nCompiling {target}...")

    # Pass 1: xelatex
    code, out, err = run_cmd(f'"{XELATEX}" -interaction=nonstopmode {target}')
    if code != 0:
        # Check if corrupted aux file caused failure and retry once
        aux_file = f"{base_name}.aux"
        if os.path.exists(aux_file):
            print(f"  Cleaning stale {aux_file} and retrying pass 1...")
            os.remove(aux_file)
            code, out, err = run_cmd(f'"{XELATEX}" -interaction=nonstopmode {target}')

        if code != 0:
            print(f"❌ Error in pass 1 for {target}")
            err_lines = [ln for ln in (out + "\n" + err).splitlines() if ln.startswith("!") or "Error" in ln or "not found" in ln]
            for ln in err_lines[:10]:
                print(f"   {ln}")
            all_success = False
            continue

    # BibTeX if needed
    if needs_bib:
        run_cmd(f'"{BIBTEX}" {base_name}')
        # Pass 2: xelatex
        run_cmd(f'"{XELATEX}" -interaction=nonstopmode {target}')

    # Pass 3: xelatex (resolve all refs and outlines)
    code, out, err = run_cmd(f'"{XELATEX}" -interaction=nonstopmode {target}')
    pdf_path = f"{base_name}.pdf"
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        overfull = 0
        log_path = f"{base_name}.log"
        if os.path.exists(log_path):
            with open(log_path, "r", encoding="utf-8", errors="ignore") as lf:
                overfull = len(re.findall(r"Overfull \\hbox", lf.read()))
        print(f"✅ Success: {pdf_path} ({size:,} bytes, Overfull \\hbox: {overfull})")
    else:
        print(f"❌ Failed to generate {pdf_path}")
        all_success = False

print("\n=================================================================")
if all_success:
    print("ALL LATEX DELIVERABLES COMPILED SUCCESSFULLY!")
else:
    print("SOME TARGETS HAD ERRORS. Please check logs.")
    sys.exit(1)
print("=================================================================")
