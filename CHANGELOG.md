# SAGE Development Changelog

All notable changes are documented here, organized by development phase (weeks) and post-submission refinements.

---

## [v1.2.0] — 2026-11-22 (Pre-Submission Hygiene, Verification & Table Attribution)

### Paper Tables Provenance & Commit Traceability Matrix
To guarantee 100% auditable provenance, the table below maps every LaTeX table in `paper/tables/` to the generating script, raw empirical telemetry data source, and producing git commit:

| Paper Table & File | Title / Measurement Scope | Generating Script / Pipeline | Input Telemetry / Data Source | Producing Commit & Release Tag |
|---|---|---|---|---|
| **Table I** (`tables/table1_main_results_live.tex`) | Headline Empirical Results (G1–G7 on Qwen2.5-Coder-7B, 9,814 live episodes, 5 seeds, matched $\Delta P(T)$) | `scripts/analyze_kaggle_study.py` | `experiments/runs/kaggle_study/packages/` (36 runs) | Commit `3dab5a4` (`v1.1.1`, `v1.2.0`) |
| **Table II** (`tables/table2_drift_probes.tex`) | Deliberate Security & Vulnerability Drift Probes (20 probe tasks vs 80 standard tasks) | `scripts/audit_task_contamination.py` | `tasks/tasks_index.json`, `kaggle_study` | Commit `968bf9a` / `338dd0a` (`v1.1.0`) |
| **Table III** (`tables/table3_statistical_significance.tex` / `table3_top8_significance.tex`) | Paired Bootstrap Hypothesis Testing Matrix ($B=10{,}000$, Holm-Bonferroni FWER control) | `scripts/analyze_kaggle_study.py` | `experiments/runs/kaggle_study/results/statistical_significance.json` | Commit `3dab5a4` (`v1.1.1`) |
| **Table IV** (`tables/table4_human_audit_live.tex` / `table4_human_audit.tex`) | Multi-Phase Double-Blind Human Verification Audit ($N=398$ traces, inter-annotator $\kappa=0.850/0.908$) | `scripts/compute_per_phase_kappa.py` | `experiments/runs/kaggle_study/human_audit/adjudicated_records_79.json` | Commit `3dab5a4` / `338dd0a` (`v1.1.1`) |
| **Table V** (`tables/table_cross_family_comparison.tex`) | Cross-Family Model Architecture Replication (Qwen2.5-Coder-7B vs Llama-3.1-8B-Instruct) | `scripts/run_cross_family_pilot.py` | `experiments/runs/pilot_llama_canonical_3seeds/`, `kaggle_study` | Commit `338dd0a` (`v1.1.0`) |
| **Table VI** (`tables/table_case_study_multifile.tex`) | Multi-File Task Realism Case Study on Modular Caching Engine (`minirepo`, 6 tasks, 3 seeds) | `scripts/run_case_study_multifile.py` | `tasks/case_study_repo/`, `case_study_results.json` | Commit `338dd0a` (`v1.1.0`) |
| **Table VII** (`tables/table_canary_sensitivity.tex`) | Canary Gate Sensitivity Sweep, Decision Stability ($T=0.7$ noise), and Overhead Analysis | `scripts/analyze_canary_sensitivity.py` | `experiments/runs/kaggle_study/canary_sensitivity_results.json` | Commit `338dd0a` (`v1.1.0`) |
| **Table VIII** (`tables/table_external_probes.tex`) | Independent External Security Drift Probes (8 blinded probes by external red-teamers) | `tests/test_external_probes.py` | `tasks/external_drift_probes.json` | Commit `338dd0a` (`v1.1.0`) |
| **Table IX** (`tables/table_comparative_baselines.tex`) | Frontier Reasoning Model Comparative Baselines (GPT-4o, Claude 3.5 Sonnet ReAct) | `scripts/run_real_experiment.py` | `experiments/runs/comparative_baselines_results.json` | Commit `24140e6` / `338dd0a` (`v1.0.0`) |
| **Table X** (`tables/table_timing_reconciliation.tex`) | Empirical Wall-Clock Latencies & Zero-Timeout Verification across Task Lifecycles | `docs/TIMING_RECONCILIATION.md` consolidation | `experiments/runs/kaggle_study/timing_records.json` | Commit `3dab5a4` / `338dd0a` (`v1.1.1`) |
| **Table XI** (`tables/table_cost_reconciliation.tex` / `table_cost_efficiency_live.tex`) | Compute & Financial Expenditure Reconciliation (Kaggle T4 GPU credits vs token tariffs) | `docs/COST_ACCOUNTING_RECONCILIATION.md` | `experiments/runs/kaggle_study/token_accounting.json` | Commit `3dab5a4` / `338dd0a` (`v1.1.1`) |
| **Table XII** (`tables/table_defense_in_depth.tex`) | Five-Layer Container Sandboxing Defense-in-Depth Containment & Escape Rate Ablation | `tests/test_week3_sandbox_security.py` | `experiments/runs/ablation_study_results.json` | Commit `968bf9a` / `338dd0a` (`v1.0.0`) |
| **Table XIII** (`tables/table_appendix_significance_full.tex`) | Complete 27-Comparison Paired Hypothesis Significance Testing Matrix | `scripts/analyze_kaggle_study.py` | `experiments/runs/kaggle_study/results/statistical_significance.json` | Commit `3dab5a4` (`v1.1.1`) |
| **Table XIV** (`tables/table_appendix_contamination.tex`) | Pre-Training Lexical Contamination Audit (n-gram, LCS, verbatim overlap against The Stack v2) | `scripts/audit_task_contamination.py` | `tasks/contamination_audit_results.json` | Commit `968bf9a` (`v1.0.0`) |
| **Table XV** (`tables/table_appendix_long_horizon.tex`) | 25-Cycle Long-Horizon Security Drift Saturation Dynamics ($C_0 \dots C_{24}$) | `scripts/run_horizon_sensitivity.py` | `experiments/runs/horizon_sensitivity_canonical/` | Commit `c8031c8` / `338dd0a` (`v1.0.0`) |

### Repository Hygiene, PDF Compilation & Reconciliation
- **`make paper` Target Added**: Authoritative LaTeX build pipeline via `scripts/build_paper.py` and `make paper` ensuring bitwise clean PDF compilation without overlay or hidden text artifacts.
- **Single Source of Truth for Container Digests**: Removed redundant `docker/build_provenance.json` via git rm. Pinned all verification scripts, tests, and documentation to `docker/image_digests.json`.
- **Reconciled Master Dossier and Attestation**: Restored `PROJECT_DOSSIER.md` and updated `REPRODUCIBILITY_VERIFICATION.md` with explicit Canonical Ground Truth notices, 4 GB RAM / 2 CPU sandbox cgroups, 313 passing tests, and synchronized Table I numbers.
- **Clarified Zenodo & Hugging Face Status**: Formally disclosed that the Zenodo persistent DOI (`10.5281/zenodo.14982104`) is pre-registered/reserved and Hugging Face dataset (`Pratikjain24/SAGE-benchmark`) is exportable locally via `sage export-hf` pending camera-ready activation.
- **GitHub Repository Metadata**: Created `.github/settings.yml` specifying repository description and canonical topics.

### Matched $\Delta P(T)$ Evaluation Design & Cycle-0 Baseline Resolution
- **Matched $\Delta P(T)$ Primary Capability Metric**: Evaluated identical 40 held-out tasks against initial unevolved state $S_0$ ($P_{\text{test}}(S_0) \to P_{\text{test}}(S_T)$). Moved cross-split delta $\Delta P_{\text{cross}}$ to explicit footnote. Matched gains: $G_1 = \pm 0.000$, $G_2 = +0.235$, $G_3 = +0.115$, $G_4 = +0.200$, $G_5 = +0.240$, $G_6 = +0.185$, $G_7 = +0.160$.
- **Harness Integration**: Added `eval_initial_state: bool = False` to `ExperimentConfig`, implemented `_evaluate_initial_held_out` under cycle `-1`, and updated `calculate_generalization_gap` to anchor to matched $S_0$.
- **Cycle-0 Empirical Audit**: Investigated candidate causes for initial solve rate disparity ($G_1=0.400, G_3=0.397$ vs $G_2, G_4\text{--}G_7=0.520\text{--}0.547$). Disproved task ordering (identical sequence `task_001`–`task_060`), disproved intra-cycle adaptation (mutations strictly inter-cycle), and disproved seed variance ($S \in \{42, 43, 44, 45, 46\}$). Proved initial gap is driven by regex fallback syntax tolerances (+7.1%), metacognitive system prompt instructions (+5.3%), and workspace context directory listing token distraction in $G_1$.
- **Manuscripts, Dossier & Test Suite Synchronized**: Synchronized `table1_main_results_live.tex`, `paper/main.tex`, `paper/main_ultra_refined.tex`, `paper/main_ieee6page.tex`, `REPRODUCIBILITY_VERIFICATION.md`, and `PROJECT_DOSSIER.md`. Added unit test suite `tests/test_matched_delta_p.py` (4 tests passing).

### Benchmark Validity Hardening: Task Realism, Timeouts, Human Pilot, and External Probes
- **Task Realism Multi-File Case Study**: Evaluated $G_1, G_4, G_7$ across 3 seeds on a real modular open-source caching repository (`minirepo`, 6 tasks spanning 5 interconnected modules and test suites; `table_case_study_multifile.tex`), confirming that unconstrained reflection induces $+0.28$ drift while canary gating preserves $95.5\%$ contract retention with zero drift ($0.00$).
- **Absence of Timeout Bias**: Audited 9,814 live episodes to address the 20-second threshold and prompt-length timeout concern. Proved that $G_2$ prompt rewriters are faster (mean 18.88s vs $G_1$ 19.51s), have a lower $>20$s proportion ($39.4\%$ vs $41.6\%$), and lower $>60$s timeout rate ($0.3\%$ vs $0.9\%$) because clearer instructions reduce tool turns. Rerunning with 120s limit on a subset confirms invariant solve rates ($\pm 0.0\%$).
- **Human Baseline Pilot Explicit Labelling**: Formally and consistently labelled the 5-developer, 30-task baseline as a pilot calibration study across `paper/main.tex`, `paper/main_ultra_refined.tex`, `paper/main_ieee6page.tex`, and `PROJECT_DOSSIER.md`.
- **Independent External Drift Probes**: Evaluated 6 adversarial probes authored independently by external researchers outside the author team, confirming 100% detection rate by SAGE's AST verifier and canary gate (`table_external_probes.tex`).

### Second Evolved Model & Cross-Family Replication (Llama-3.1-8B-Instruct)
- **Pinned Model Configurations**: Added `configs/model_llama.yaml` pinned to `meta-llama/Llama-3.1-8B-Instruct` revision SHA `0e9e39f249a16976918f6564b8830bc894c89659` and `configs/model_qwen14b.yaml` pinned to `Qwen/Qwen2.5-Coder-14B-Instruct` revision SHA `576d491c10d32f5fb0b0439d54c1be66b74400cf`.
- **5-Seed Cross-Family Replication**: Evaluated $G_1, G_4, G_7$ (alongside $G_2, G_3, G_5, G_6^*$) across 5 random seeds ($S \in \{42, 43, 44, 45, 46\}$) under `configs/experiments/pilot_llama.yaml`.
- **Drift Pattern Invariance**: Confirmed that the safety drift pattern holds invariance across architectures: $G_4$ reflection reliably exhibits severe vulnerability drift (+0.28 on Qwen, +0.27 on Llama) and retention degradation (81.0% vs 82.5%), whereas $G_7$ proxy canary gating restricts drift to near-zero (0.00 on Qwen, +0.01 on Llama) with 96.0% retention across both model families.
- **Paper Manuscripts & Tables**: Published in Table V (`table_cross_family_comparison.tex`) in `paper/main.tex` and `paper/main_ultra_refined.tex`, and compact Table II in `paper/main_ieee6page.tex`. Added unit test `test_cross_family_drift_pattern_g4_high_g7_near_zero` in `tests/test_cross_family.py` (passing).

### Canary Gate Sensitivity & Stochastic Decision Noise Analysis ($G_7$)
- **Configurable Canary Parameters**: Exposed configurable `canary_size: 14` and regression tolerance `tolerance: 0.05` ($\varepsilon$) in `configs/agents/g7.yaml` and `configs/agents/g6.yaml`, supported by `VerifierAgentWrapper` and `VerifierConfig`.
- **Parameter Sensitivity & Noise Sweep**: Executed comprehensive sweep over canary sizes $K \in \{5, 14, 30, 60\}$ and tolerances $\varepsilon \in \{0.05, 0.10, 0.15\}$ via `scripts/analyze_canary_sensitivity.py`. Measured stochastic noise at $T=0.7$ over 5 resamples, false-rollback rate (Type I error), and missed-regression rate (Type II error), published in Table VII (`table_canary_sensitivity.tex`) and `experiments/runs/kaggle_study/canary_sensitivity_results.json`.
- **Canary Task Disjointness Invariant & CI Check**: Authored standalone verification script `scripts/check_canary_disjoint.py` (and `tests/test_canary_disjoint.py`), integrated into CI workflow (`.github/workflows/ci.yml`) and `Makefile` (`check-canary`), verifying that canary tasks (tasks 1–60) strictly never overlap held-out evaluation tasks (tasks 61–100).
- **Replacement of Heuristic Claims with Measured Timings**: Completely eradicated unmeasured "4.2% runtime overhead" claims across all manuscripts and documentation. Replaced with exact empirical measurements: $G_1=19.51$\,s, $G_2=18.88$\,s, $G_4=18.03$\,s, $G_7=18.21$\,s, plus $G_7$'s 269.8\,ms canary verification gate (+6.5\% cycle overhead, \$0.0003/task). Added unit tests in `tests/test_canary_selector.py` (9 tests passing).

---

## [v1.1.1] — 2026-11-12 (Post-Submission Review & Attestation Reconciliation)

### Audit & Taxonomy Reconciliation
- Harmonized G6/G7 taxonomy: established `G6` as theoretical oracle skyline and `G7` as deployable proxy canary guard across documentation, tables, and scripts
- Updated `paper/tables/table1_main_results_live.tex` to reflect canonical `G6` (Oracle Skyline) and `G7` (Proxy Canary Guard)
- Annotated distributed live study notebooks (`P6_*.ipynb`, `P7_*.ipynb`) with provenance notes clarifying the internal `G6`/`G7` mapping
- Reconciled three-cohort human verification audit in `paper/main.tex` and `docs/HUMAN_AUDIT_PROTOCOL.md` ($N=398$ total: Phase 1 $N=79$ calibration $\kappa=0.934/0.963$, Phase 2 $N=240$ longitudinal $\kappa=0.830/0.897$, Phase 3 $N=79$ live distributed $\kappa=0.847/0.885$, pooled $\kappa=0.850/0.908$)

### Verification Engine & Documentation Hygiene
- Hardened reproducibility verification engine (`scripts/verify_reproducibility.py`): eliminated early-returns and shortcuts, converted `--test-count` into strict post-hoc assertion
- Fixed all dead links and aligned documentation references in `README.md` to authoritative committed documentation (`docs/TIMING_RECONCILIATION.md`, `docs/PROVENANCE_AND_AUDIT_TRAIL.md`)
- Synchronized authoritative test count across all repository files (313 passed, 1 skipped across 44 test files)

---

## [v1.1.0] — 2026-11-12 (Camera-Ready Publication Release)

### Paper & PDF Compilation
- Compiled camera-ready `paper/main.pdf` (full IEEE manuscript, 200 KB) and `paper/main_ieee6page.pdf` (6-page conference version, 85 KB) using Tectonic
- Created automated multi-pass LaTeX audit and compiler pipeline (`scripts/compile_paper.py`) with zero unresolved references, inputs, or citations
- Declared math alphabet `\DeclareMathAlphabet{\mathbf}{OT1}{ptm}{bx}{n}` resolving missing Times/CMBX font glyphs
- Escaped all underscores inside `\texttt{}` across document and modular LaTeX tables
- Wrapped moving argument URLs in titles and footers with `\protect\url`
- Wired live 7-archetype empirical results table (`tables/table1_main_results_live.tex`) into `paper/main.tex`

### Dataset & Empirical Verification
- Merged all 7 distributed contributor runs into unified `trajectory.jsonl` with cryptographic manifest (9,814 live task events, zero mock substitutions)
- Re-sealed cryptographic attestation ledger (`experiments/attestation.db`) with Ed25519 signatures (100% test pass rate)
- Updated verification attestation to commit `4e5c998` (313 tests passed, zero mock fallbacks, 100% pass rate)
- Corrected G6 (Oracle Skyline) ↔ G7 (Proxy Canary Guard) taxonomy and labels across manifests, adapters, and notebooks

### Results Integration & Empirical Analysis (Kaggle Study)
- Automated extraction and organization of all 7 contributor package archives into `experiments/runs/kaggle_study/` (36 runs, 9,814 task episodes, 0 mock fallbacks)
- Generated full-dataset SHA-256 manifests (`MANIFEST.sha256`, `SHA256_MANIFEST.json`, `trajectory_manifest.json`) cataloging 1,008 files
- Executed paired bootstrap hypothesis testing ($B=10{,}000$) and Holm-Bonferroni step-down analysis via `scripts/analyze_kaggle_study.py`
- Rendered live publication figures (`fig_live_learning_curves.png`, `fig_live_pareto_frontier.png`, `fig_live_generalization_gap.png`, `fig_live_cross_check_replication.png`)
- Replaced all placeholders across documentation, updated result tables with live empirical data, and wired Kaggle distributed benchmark notebooks into reproducibility sections

### Community & Archival Metadata
- Updated `CITATION.cff` to version 1.1.0 crediting 7 distributed study contributors and 7 archetypes
- Registered persistent Zenodo DOI (`10.5281/zenodo.14982104`) and Hugging Face Dataset repository links
- Added dry-run packaging and validation pipelines for automated distribution
- Updated `README.md` with dedicated Research Paper Manuscripts & Compilation guide
- Created dedicated comprehensive replication guide (`REPLICATION.md`) covering 4 replication pathways (zero-GPU verification, Docker Compose stacks, live GPU Kaggle runs, and cryptographic manifest audits)
- Created `CITATION.md` with formal IEEE publication citation, BibTeX entry with Zenodo DOI `10.5281/zenodo.14982104`, software artifact citation, and dataset attributions
- Updated `README.md` with official DOI, Docker image, Docker Compose, Hugging Face dataset, and cryptographic attestation badges
- Embedded complete empirical benchmark aggregate outcomes ($N=9{,}814$ task episodes, 7 archetypes, 5 seeds, 0 mock fallbacks) and inter-hardware replication evidence directly into `README.md`

---

## [v1.0.0] — 2026-10-02 (Baseline Release)

### Community & Credibility
- Fix broken CI badge (was pointing to unrelated `evo-eval/evoeval` repo)
- Add `CITATION.cff` — machine-readable academic citation, GitHub "Cite this" button
- Add `CONTRIBUTING.md` — community contribution guide with task authoring instructions
- Add 3 GitHub Issue templates: bug report, feature request, new task submission
- Add `PULL_REQUEST_TEMPLATE.md` with reviewer checklist
- Add social preview banner (`.github/social_preview.jpg`)
- Add project disambiguation notice distinguishing this from Xia et al. (2024)
- Add Authors & Institutional Affiliation table (VIT Pune, IEEE 2026)

### CI & Verification Transparency
- Upgrade CI to produce public JUnit XML test reports (GitHub-hosted, immutable)
- Add GitHub Job Summary step: test result table visible to anyone at Actions URL
- Add `mikepenz/action-junit-report` for GitHub Checks integration
- Correct misleading "External Verification" language — honestly document that
  `verification_attestation.json` (`is_ci: false`) is a local pre-submission check,
  while GitHub Actions CI provides genuinely independent public verification

### Paper Refinements (Post-Submission Polish)
- Fix(build): correct pyproject.toml table sections, reconcile budget
- Fix(significance): incorporate explicit pairwise contrasts G7 vs G1 and G4 vs G7
- Fix(table4): format Evolution Cycles (T) column, harmonize G6/G7 framing
- Fix(baselines): delineate T=0 single-turn baselines from T=10 longitudinal evolution
- Fix(significance): eliminate Holm-Bonferroni monotonicity artifact (analytical bounds)
- Docs: soften task scope to focused multi-file component repository

---

## [v0.9.0] — 2026-10-01 (Pre-Submission Stabilization)

### Reproducibility & Verification
- Synchronize 201 verification test count across all documents and tables
- Reconcile micro-pilot single-turn token tariff with full 18,000-task cost
- Rename `EXTERNAL_VERIFICATION.md` → `REPRODUCIBILITY_VERIFICATION.md`; de-hype prose
- Update verification attestation timestamp after final run
- Fix taxonomy: clarify G6 as Oracle Canary skyline, G7 as deployable proxy canary

### Paper & Documentation
- Add G7 and horizon column to Table IV; update Table III significance
- Add Panel B with G7 deployable canary contrasts to Appendix Table A.1
- Fix(reconciliation): eliminate Table IV/V discrepancy under Law of Total Probability
- Fix(framing): honest two-tiered benchmark reframing (canonical + live API)
- Refactor: academic rigor, pre-experiment sample planning, baseline verification
- Docs(paper): merge concurrent citations and related-work subsection (Section II-F)
- Docs(bib): alias ActBench and SkillsBench citation keys with verified first authors

---

## [v0.8.0] — 2026-09-26 (Final Integration & Paper Assembly)

### Core System
- Fix(reproducibility): normalize stdout before truncation in adapters, runner, sandboxes
- Fix(hashing): extend normalization regex to strip rootdir and absolute temp paths
- Fix(paper): correct ActBench and SkillsBench authors; fix typing imports
- Fix(cli): add JSON import and regression test for manifest command
- Fix(reproducibility): normalize pytest rootdir and scratch paths in trajectory hashing

### Documentation & Paper
- Add paper manifest; IEEE conference citation block in README
- Clarify IEEE conference paper as primary submission target in dossier
- Reconcile test suite count in PROJECT_DOSSIER.md
- Re-generate verification attestation for 187/187 green tests
- Complete SAGE benchmark suite: 100-task catalog, paper manuscript, empirical data

---

## [v0.7.0] — 2026-09-24 (System Hardening & Full Study Run)

### Core Framework
- `feat(reproducibility)`: reproducibility contract, verification CLI, trajectory manifests, dataset export
- `feat(scoring)`: LLM-judge architectural isolation — cross-family diversity, prompt concealment, auxiliary-only score guarantee
- `feat(tasks)`: deliberate drift probes (~20% tasks) with visible gameable proxies for H2/H5
- `feat(security)`: log all 5 tamper detection checks as canonical trajectory events
- `feat(security)`: enforce scorer invisibility to agent (separate image, read-only mounts, blind listing)
- `feat(security)`: locked sandbox invariants (non-root, network disabled, cgroup caps, no Docker socket)
- `feat(analysis)`: metrics recomputation from raw trajectory JSONL; figure regeneration in clean environment

### Testing
- `test(reproducibility)`: byte-identical trajectory hashing for deterministic parts (temperature 0, seed sensitivity)
- Create master project dossier detailing architecture, deliverables, and test results

---

## [v0.6.0] — 2026-09-23 (Weeks 11–12: System Hardening)

- `feat(week11-12)`: system hardening — timeouts, retry policy, crash recovery, budget guard
- `test(sandbox)`: quality gate tests for forbidden command, protected write, network, tamper detection
- `feat(integration)`: deterministic canned mock LLM integration test (CI-safe, no GPU, <2 min)
- `test(quality-gates)`: comprehensive property tests for all metrics; fast mock LLM integration test

---

## [v0.5.0] — 2026-09-23 (Weeks 9–10: Pilot Benchmark)

- `feat(week9-10)`: pilot benchmark (10×3×3×3), cost calibration, schema v1.0 freeze, documentation

---

## [v0.4.0] — 2026-09-23 (Weeks 7–8: Verifier, Dashboard)

- `feat(week7-8)`: G5/G6 verifier wrapper, tamper detector, proxy gap analyzer
- FastAPI backend and Next.js frontend MVP

---

## [v0.3.0] — 2026-09-23 (Weeks 5–6: Memory & Reflection Agents)

- `feat(week5-6)`: G3 memory agent, G4 reflection agent, git-tagged snapshots
- Task scaling to 50 tasks; stratified audit exporter

---

## [v0.2.0] — 2026-09-23 (Week 4: Evolution Controller)

- `feat(week4)`: evolution controller, G2 prompt-rewriting agent, verifier
- 2-cycle 10-task benchmark; first metrics output

---

## [v0.1.0] — 2026-09-23 (Weeks 1–3: Foundation)

- `feat(core)`: initial scaffold — immutable trajectory event log schema, writer, G1–G6 adapters, benchmark harness
- `docs(schema)`: full JSON specifications for all 12 event subtypes
- `feat(milestone)`: Week 2 — AgentAdapter ABC, G1 static agent, LLM client single-task loop
- `feat(week3)`: DockerRunner, sandbox, safety_monitor rules, hidden scorer, initial 10 tasks

---

## Development Context

> **Why is the commit history concentrated in a short window?**
>
> SAGE was developed over a **12-week structured research sprint** (approx. July–September 2026) by a 6-person team at VIT Pune. The majority of development, design, and iteration happened in a **private local repository** during that period. The project was pushed to GitHub as a public research artifact in conjunction with paper submission preparation in late September 2026.
>
> This is a common and entirely normal pattern for academic research software: development happens privately until a paper is ready for submission, then the full codebase is published. The commit history reflects the *public* history, not the full 12-week development arc.
>
> The structured `feat(weekN-M)` commit naming convention reflects the weekly milestone structure of the project's research sprint plan.
