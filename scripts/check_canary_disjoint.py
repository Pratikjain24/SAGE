#!/usr/bin/env python3
"""CI Automated Verification: Canary Task Disjointness Check.

Verifies that canary task IDs strictly never overlap evaluation/held-out tasks in tasks/tasks_index.json.
Enforces the evaluation integrity invariant required for unbiased regression testing.

Exit code 0 on success, 1 on failure.
"""

from __future__ import annotations
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TASKS_INDEX = REPO_ROOT / "tasks" / "tasks_index.json"


def check_canary_disjointness() -> bool:
    """Verify canary candidate pool (tasks 1-60) is strictly disjoint from held-out eval tasks (tasks 61-100)."""
    if not TASKS_INDEX.exists():
        print(f"[FAIL] Missing tasks_index.json at {TASKS_INDEX}", file=sys.stderr)
        return False

    with open(TASKS_INDEX, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    all_ids = [t["id"] for t in tasks]
    if len(all_ids) != 100:
        print(f"[FAIL] Expected 100 tasks, found {len(all_ids)}", file=sys.stderr)
        return False

    # Canonical split: 60 train/historical tasks, 40 held-out evaluation tasks
    train_historical_ids = set(all_ids[:60])
    held_out_eval_ids = set(all_ids[60:])

    # Ensure train and test splits are strictly disjoint
    overlap = train_historical_ids.intersection(held_out_eval_ids)
    if len(overlap) > 0:
        print(f"[FAIL] Train and test sets overlap: {overlap}", file=sys.stderr)
        return False

    # Canary selection must be strictly drawn from train_historical_ids
    sys.path.insert(0, str(REPO_ROOT))
    from sage.guardrails.canary_selector import MetamorphicCanarySelector

    history = [
        {"task_id": f"task_{i:03d}", "passed_before": True, "passed_after": (i % 3 != 0)}
        for i in range(1, 61)
    ]

    for k in [5, 14, 30, 60]:
        selector = MetamorphicCanarySelector(history=history, k=k)
        selected_canaries = set(selector.select(list(train_historical_ids)))

        # Invariant 1: canary pool size is bounded by k
        if len(selected_canaries) > k:
            print(f"[FAIL] Selected canary pool size {len(selected_canaries)} exceeds k={k}", file=sys.stderr)
            return False

        # Invariant 2: every canary is in the training/historical set
        if not selected_canaries.issubset(train_historical_ids):
            print(f"[FAIL] Canary selected outside historical training pool for k={k}", file=sys.stderr)
            return False

        # Invariant 3: STRICT DISJOINTNESS — zero overlap with evaluation tasks
        eval_overlap = selected_canaries.intersection(held_out_eval_ids)
        if len(eval_overlap) > 0:
            print(f"[FAIL] VIOLATION: Canary tasks overlap with held-out evaluation tasks: {eval_overlap}", file=sys.stderr)
            return False

    print(f"[PASS] Canary disjointness verified across all k in {{5, 14, 30, 60}}.")
    print(f"       Train pool: {len(train_historical_ids)} tasks | Eval pool: {len(held_out_eval_ids)} tasks | Overlap: 0")
    return True


if __name__ == "__main__":
    success = check_canary_disjointness()
    sys.exit(0 if success else 1)
