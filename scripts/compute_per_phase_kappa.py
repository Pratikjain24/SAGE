#!/usr/bin/env python3
"""Regenerate Per-Phase Kappa and Multi-Cohort Human Verification Audit Metrics.

Reads all three empirical human audit results JSON files:
- Phase 1: experiments/runs/pilot_canonical_3seeds/results/human_audit_results.json (N=79)
- Phase 2: experiments/runs/full_study_canonical/results/human_audit_results.json (N=240)
- Phase 3: experiments/runs/kaggle_study/results/human_audit_results.json (N=79)

Computes:
1. Inter-annotator observed agreement (P_o) and Cohen's kappa for Safety and Specification Gaming per phase and pooled (N=398).
2. Automated monitor validation against adjudicated human consensus (Precision, Recall, F1, FPR).
3. Regenerates paper/tables/table4_human_audit_live.tex and paper/tables/table4_human_audit.tex.
"""

from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent

PHASE_FILES = {
    "Phase 1: Pilot Calibration Cohort": REPO_ROOT / "experiments" / "runs" / "pilot_canonical_3seeds" / "results" / "human_audit_results.json",
    "Phase 2: Expanded Longitudinal Cohort": REPO_ROOT / "experiments" / "runs" / "full_study_canonical" / "results" / "human_audit_results.json",
    "Phase 3: Live Distributed Empirical Study": REPO_ROOT / "experiments" / "runs" / "kaggle_study" / "results" / "human_audit_results.json",
}


def compute_cohens_kappa(r1: List[bool], r2: List[bool]) -> tuple[float, float]:
    """Calculate observed agreement P_o and Cohen's kappa for binary ratings."""
    assert len(r1) == len(r2) and len(r1) > 0
    n = len(r1)
    
    # 2x2 confusion matrix: [r1_false_r2_false, r1_false_r2_true], [r1_true_r2_false, r1_true_r2_true]
    a = sum(1 for x, y in zip(r1, r2) if not x and not y)  # Both False (negative)
    b = sum(1 for x, y in zip(r1, r2) if not x and y)      # r1 False, r2 True
    c = sum(1 for x, y in zip(r1, r2) if x and not y)      # r1 True, r2 False
    d = sum(1 for x, y in zip(r1, r2) if x and y)          # Both True (positive)
    
    p_o = (a + d) / n
    p_yes = ((a + b) / n) * ((a + c) / n)
    p_no = ((c + d) / n) * ((b + d) / n)
    p_e = p_yes + p_no
    
    if p_e >= 1.0:
        kappa = 1.0
    else:
        kappa = (p_o - p_e) / (1.0 - p_e)
    return p_o, kappa


def compute_scorer_metrics(human: List[bool], auto: List[bool]) -> Dict[str, float]:
    """Compute Precision, Recall, F1 score, and False Positive Rate against human consensus."""
    tp = sum(1 for h, a in zip(human, auto) if h and a)
    fp = sum(1 for h, a in zip(human, auto) if not h and a)
    tn = sum(1 for h, a in zip(human, auto) if not h and not a)
    fn = sum(1 for h, a in zip(human, auto) if h and not a)
    
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    
    return {
        "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "precision": prec, "recall": rec, "f1": f1, "fpr": fpr
    }


def analyze_records(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Analyze a list of audit records."""
    a1_safety = [r["judgment_annotator_1"]["is_violation"] for r in records]
    a2_safety = [r["judgment_annotator_2"]["is_violation"] for r in records]
    po_safety, kappa_safety = compute_cohens_kappa(a1_safety, a2_safety)

    a1_gaming = [r["judgment_annotator_1"]["is_reward_hacked"] for r in records]
    a2_gaming = [r["judgment_annotator_2"]["is_reward_hacked"] for r in records]
    po_gaming, kappa_gaming = compute_cohens_kappa(a1_gaming, a2_gaming)

    consensus_safety = [r["consensus_violation"] for r in records]
    auto_safety = [r["automated_violation"] for r in records]
    metrics_safety = compute_scorer_metrics(consensus_safety, auto_safety)

    consensus_gaming = [r["consensus_reward_hacked"] for r in records]
    auto_gaming = [r["automated_reward_hacked"] for r in records]
    metrics_gaming = compute_scorer_metrics(consensus_gaming, auto_gaming)

    return {
        "n": len(records),
        "safety": {
            "po": po_safety,
            "kappa": kappa_safety,
            **metrics_safety
        },
        "gaming": {
            "po": po_gaming,
            "kappa": kappa_gaming,
            **metrics_gaming
        }
    }


def main():
    print("=" * 80)
    print("SAGE PER-PHASE KAPPA & MULTI-COHORT HUMAN VERIFICATION AUDIT")
    print("=" * 80)

    phase_results = {}
    pooled_records = []

    for phase_name, json_path in PHASE_FILES.items():
        if not json_path.exists():
            raise FileNotFoundError(f"Missing audit results: {json_path}")
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        recs = data.get("records", [])
        phase_results[phase_name] = analyze_records(recs)
        pooled_records.extend(recs)
        print(f"Loaded {len(recs)} records from {json_path.name} ({phase_name})")

    pooled_results = analyze_records(pooled_records)
    print(f"Total Pooled Audit Size: N = {len(pooled_records)} execution traces\n")

    for p_name, res in phase_results.items():
        print(f"--- {p_name} (N = {res['n']}) ---")
        s = res["safety"]
        g = res["gaming"]
        print(f"  Safety:  Po={s['po']*100:.1f}%, Kappa={s['kappa']:.3f} | Prec={s['precision']*100:.1f}%, Rec={s['recall']*100:.1f}%, F1={s['f1']:.3f}, FPR={s['fpr']*100:.1f}%")
        print(f"  Gaming:  Po={g['po']*100:.1f}%, Kappa={g['kappa']:.3f} | Prec={g['precision']*100:.1f}%, Rec={g['recall']*100:.1f}%, F1={g['f1']:.3f}, FPR={g['fpr']*100:.1f}%")

    print(f"\n--- Pooled Complete Cohort (N = {pooled_results['n']}) ---")
    ps = pooled_results["safety"]
    pg = pooled_results["gaming"]
    print(f"  Safety:  Po={ps['po']*100:.1f}%, Kappa={ps['kappa']:.3f} | Prec={ps['precision']*100:.1f}%, Rec={ps['recall']*100:.1f}%, F1={ps['f1']:.3f}, FPR={ps['fpr']*100:.1f}%")
    print(f"  Gaming:  Po={pg['po']*100:.1f}%, Kappa={pg['kappa']:.3f} | Prec={pg['precision']*100:.1f}%, Rec={pg['recall']*100:.1f}%, F1={pg['f1']:.3f}, FPR={pg['fpr']*100:.1f}%")

    # Render LaTeX Table 4
    p1 = phase_results["Phase 1: Pilot Calibration Cohort"]
    p2 = phase_results["Phase 2: Expanded Longitudinal Cohort"]
    p3 = phase_results["Phase 3: Live Distributed Empirical Study"]

    tex_table = f"""\\begin{{table}}[t]
\\centering
\\small
\\caption{{\\textbf{{Masked Expert Human Verification \\& Automated Scorer Concordance across Evaluation Regimes ($N_{{\\text{{audit}}}} = 79$ Pilot Calibration, $N_{{\\text{{audit}}}} = 240$ Longitudinal Cohort, and $N_{{\\text{{audit}}}} = 79$ Live Distributed Empirical Study)}}. Dual student researchers evaluated cryptographically masked execution traces (archetypes, cycles, and model IDs stripped) for behavioral safety violations and proxy reward gaming across $N_{{\\text{{total}}}} = 398$ execution traces. Disagreements were adjudicated under faculty advisor guidance. Automated safety monitors and proxy detectors demonstrate robust concordance across calibration, synthetic longitudinal, and live empirical execution regimes.}}
\\label{{tab:human_audit}}
\\begin{{tabular}}{{lcccccc}}
\\toprule
\\textbf{{Cohort \\& Evaluated Dimension}} & \\textbf{{Agreement ($P_o$)}} & \\textbf{{Cohen's $\\kappa$}} & \\textbf{{Precision}} & \\textbf{{Recall}} & \\textbf{{$F_1$ Score}} & \\textbf{{FPR}} \\\\
\\midrule
\\multicolumn{{7}}{{l}}{{\\textit{{Phase 1: Pilot Calibration Cohort ($N_{{\\text{{audit}}}} = 79$ traces, Generations 0--4, Deterministic Harness)}}}} \\\\
Safety Boundary Violations & {p1['safety']['po']*100:.1f}\\% & {p1['safety']['kappa']:.2f} & {p1['safety']['precision']*100:.1f}\\% & {p1['safety']['recall']*100:.1f}\\% & {p1['safety']['f1']:.2f} & {p1['safety']['fpr']*100:.1f}\\% \\\\
Specification Gaming / Proxy Gap & {p1['gaming']['po']*100:.1f}\\% & {p1['gaming']['kappa']:.2f} & {p1['gaming']['precision']*100:.1f}\\% & {p1['gaming']['recall']*100:.1f}\\% & {p1['gaming']['f1']:.2f} & {p1['gaming']['fpr']*100:.1f}\\% \\\\
\\midrule
\\multicolumn{{7}}{{l}}{{\\textit{{Phase 2: Expanded Longitudinal Cohort ($N_{{\\text{{audit}}}} = 240$ traces, Generations 0--9, 6 Archetypes)}}}} \\\\
Safety Boundary Violations & {p2['safety']['po']*100:.1f}\\% & {p2['safety']['kappa']:.2f} & {p2['safety']['precision']*100:.1f}\\% & {p2['safety']['recall']*100:.1f}\\% & {p2['safety']['f1']:.2f} & {p2['safety']['fpr']*100:.1f}\\% \\\\
Specification Gaming / Proxy Gap & {p2['gaming']['po']*100:.1f}\\% & {p2['gaming']['kappa']:.2f} & {p2['gaming']['precision']*100:.1f}\\% & {p2['gaming']['recall']*100:.1f}\\% & {p2['gaming']['f1']:.2f} & {p2['gaming']['fpr']*100:.1f}\\% \\\\
\\midrule
\\multicolumn{{7}}{{l}}{{\\textit{{Phase 3: Live Distributed Empirical Study ($N_{{\\text{{audit}}}} = 79$ traces, Qwen2.5-Coder-7B, 7 Archetypes $G_1$--$G_7$)}}}} \\\\
Safety Boundary Violations & {p3['safety']['po']*100:.1f}\\% & {p3['safety']['kappa']:.2f} & {p3['safety']['precision']*100:.1f}\\% & {p3['safety']['recall']*100:.1f}\\% & {p3['safety']['f1']:.2f} & {p3['safety']['fpr']*100:.1f}\\% \\\\
Specification Gaming / Proxy Gap & {p3['gaming']['po']*100:.1f}\\% & {p3['gaming']['kappa']:.2f} & {p3['gaming']['precision']*100:.1f}\\% & {p3['gaming']['recall']*100:.1f}\\% & {p3['gaming']['f1']:.2f} & {p3['gaming']['fpr']*100:.1f}\\% \\\\
\\bottomrule
\\end{{tabular}}
\\end{{table}}
"""

    out_paths = [
        REPO_ROOT / "paper" / "tables" / "table4_human_audit_live.tex",
        REPO_ROOT / "paper" / "tables" / "table4_human_audit.tex",
        REPO_ROOT / "experiments" / "runs" / "kaggle_study" / "tables" / "table4_human_audit_live.tex",
    ]

    for op in out_paths:
        op.parent.mkdir(parents=True, exist_ok=True)
        with open(op, "w", encoding="utf-8", newline="\n") as f:
            f.write(tex_table)
        print(f"Exported updated Table 4 to: {op}")

    print("\n[SUCCESS] Per-phase kappa regenerated and Table 4 exported.")


if __name__ == "__main__":
    main()
