#!/usr/bin/env python3
"""Build publication paper PDFs from LaTeX source and pack Overleaf ZIP."""

import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).absolute().parent.parent
PAPER_DIR = REPO_ROOT / "paper"

def run_cmd(cmd, cwd=None, ignore_error=False):
    print(f"Running: {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if res.returncode != 0 and not ignore_error:
        print(f"[NOTE] Returncode {res.returncode}")
        if res.stderr:
            print(res.stderr[:300])
    return res.stdout

def build_manuscript(base_name: str):
    tex_file = f"{base_name}.tex"
    pdf_file = PAPER_DIR / f"{base_name}.pdf"
    t_start = time.time()
    print(f"\n==========================================")
    print(f"Compiling {tex_file} -> {base_name}.pdf")
    print(f"==========================================")
    # Pass 1
    run_cmd(["pdflatex", "-interaction=nonstopmode", tex_file], cwd=PAPER_DIR, ignore_error=True)
    # BibTeX
    try:
        subprocess.run(["bibtex", base_name], cwd=PAPER_DIR, capture_output=True)
    except Exception:
        pass
    # Pass 2 & 3
    run_cmd(["pdflatex", "-interaction=nonstopmode", tex_file], cwd=PAPER_DIR, ignore_error=True)
    run_cmd(["pdflatex", "-interaction=nonstopmode", tex_file], cwd=PAPER_DIR, ignore_error=True)

    if pdf_file.exists() and pdf_file.stat().st_mtime >= t_start - 5:
        print(f"[SUCCESS] Generated {pdf_file.name} ({pdf_file.stat().st_size:,} bytes)")
    else:
        print(f"[FAIL] {pdf_file} not updated!")
        sys.exit(1)

def main():
    manuscripts = [
        "main",
        "main_ultra_refined",
        "main_ieee6page",
    ]
    for m in manuscripts:
        build_manuscript(m)

    # Repack Overleaf package
    pack_script = REPO_ROOT / "scripts" / "pack_overleaf.py"
    if pack_script.exists():
        print("\nPacking Overleaf submission ZIP...")
        subprocess.run([sys.executable, str(pack_script)], cwd=REPO_ROOT, check=True)

    print("\n[ALL COMPLETE] Paper LaTeX sources successfully compiled to clean PDFs.")

if __name__ == "__main__":
    main()
