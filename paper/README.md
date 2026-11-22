# SAGE Research Paper Publication Package

This directory contains the camera-ready manuscripts, editable documents, LaTeX source files, tables, and figures for **"SAGE: Measuring Security Boundary Drift and Capability Retention in Self-Evolving Code Agents"**.

---

## 📄 Ready-to-Submit Manuscripts (PDF & DOCX)

| File | Format | Description | Target Use Case |
|---|---|---|---|
| **[`main.pdf`](main.pdf)** | PDF (206 KB) | **Full IEEE Manuscript** (12 sections, all tables, figures, proofs & appendices) | Archive, TechRxiv, SSRN, or unconstrained conference submission |
| **[`main_ieee6page.pdf`](main_ieee6page.pdf)** | PDF (87 KB) | **Condensed 6-Page IEEE Conference Submission** | Standard 6-page IEEE conference submission limits (CAISE, ASE, etc.) |
| **[`SAGE_IEEE_Research_Paper.docx`](SAGE_IEEE_Research_Paper.docx)** | DOCX (1.04 MB) | **Editable Microsoft Word Manuscript** | For co-author review, track changes, or journals requiring Word format |
| **[`SAGE_IEEE_Research_Paper.pdf`](SAGE_IEEE_Research_Paper.pdf)** | PDF (1.10 MB) | Compiled PDF version of the Word document | Quick visual inspection of Word formatting |
| **[`SAGE_Overleaf_Upload.zip`](SAGE_Overleaf_Upload.zip)** | ZIP (6.8 MB) | Complete self-contained Overleaf project archive | 1-click import into Overleaf or offline LaTeX compilation |

---

## 🛠️ LaTeX Source Code & Assets

| File / Folder | Description |
|---|---|
| **[`main.tex`](main.tex)** | Full IEEE LaTeX source document (`\documentclass[conference]{IEEEtran}`) |
| **[`main_ieee6page.tex`](main_ieee6page.tex)** | 6-Page IEEE LaTeX source document |
| **[`references.bib`](references.bib)** | 49-entry verified bibliography (0 missing citations) |
| **[`IEEEtran.cls`](IEEEtran.cls)** | Official IEEE conference document class stylesheet |
| **[`tables/`](tables/)** | All 20+ LaTeX table source files (`table1_main_results_live.tex`, `table4_human_audit.tex`, etc.) |
| **[`figures/`](figures/)** | All high-resolution publication PNG diagrams |
| **[`archive_neurips_extended_report.tex`](archive_neurips_extended_report.tex)** | Extended technical report version |

---

## 👥 Authors & Affiliation
- **Authors**: Pratik P. Jain, Janhavi B. Pagare, Aditya U. Dengale, Naitik K. Kharat, Shamika R. Kadam, Vikrant K. Kadam
- **Institution**: Department of Computer Engineering, Vishwakarma Institute of Technology (VIT), Pune, India

---

## 🔒 Authoritative Empirical Configuration & Calibration

All manuscripts and publication figures match the sealed run configuration from `experiments/runs/kaggle_study/config.yaml`:

| Parameter | Certified Paper / Repo Standard |
|---|---|
| **Model** | `Qwen/Qwen2.5-Coder-7B-Instruct` (`c03e6d358207e414f1eca0bb1891e29f1db0e242`) |
| **Sampling Temperature** | **`0.2`** (Top-p: `0.95`, Max Tokens: `1024`, Context: `32768`) |
| **Evaluated Seeds** | **5 Seeds: `42, 43, 44, 45, 46`** (Seeds 42–46 across G1–G7) |
| **Sandbox Execution Limits** | **`4 GB RAM / 2 CPUs`** (4096 MB, 2.0 CPUs, 256 PIDs, `--network none`) |
| **Regression Test Suite** | **`313 passed, 0 failures, 1 skipped`** (across 44 test files) |
| **Sandbox Container Digest** | `sha256:3d93c20b51c7f04fdd3fb64f5bab0671cb99dc7b3ed419ed36cabb829b358401` |
| **Scorer Container Digest** | `sha256:4e5784ddded9b42ad9bf42917a5a35266ce070d5ec34e39772c39b3b31eefa34` |
| **Backend API Digest** | `sha256:ce8558ff25e10dd6ab2d05a47479de992e6c1bef21e9e14f6781b1e1547b252e` |
| **Frontend UI Digest** | `sha256:c419ea714fb6dc2d1145db219b31011f5df1d00504033665aabc072b3e6fc333` |
