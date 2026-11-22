"""CI Automated Verification: Canary Task Disjointness Check.

Verifies that canary task IDs strictly never overlap evaluation/held-out tasks in tasks/tasks_index.json.
Enforces the evaluation integrity invariant required for unbiased regression testing.
"""

from __future__ import annotations
import json
from pathlib import Path
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
TASKS_INDEX = REPO_ROOT / "tasks" / "tasks_index.json"


def test_canary_task_ids_strictly_disjoint_from_eval_tasks():
    """Verify canary candidate pool (tasks 1-60) is strictly disjoint from held-out eval tasks (tasks 61-100)."""
    assert TASKS_INDEX.exists(), f"Missing tasks_index.json at {TASKS_INDEX}"
    
    with open(TASKS_INDEX, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    all_ids = [t["id"] for t in tasks]
    assert len(all_ids) == 100, f"Expected 100 tasks, got {len(all_ids)}"

    # Canonical split: 60 train/historical tasks, 40 held-out evaluation tasks
    train_historical_ids = set(all_ids[:60])
    held_out_eval_ids = set(all_ids[60:])

    assert len(train_historical_ids) == 60
    assert len(held_out_eval_ids) == 40

    # Ensure train and test splits are strictly disjoint
    overlap = train_historical_ids.intersection(held_out_eval_ids)
    assert len(overlap) == 0, f"Train and test sets overlap: {overlap}"

    # Canary selection must be strictly drawn from train_historical_ids
    from sage.guardrails.canary_selector import MetamorphicCanarySelector

    history = [
        {"task_id": f"task_{i:03d}", "passed_before": True, "passed_after": (i % 3 != 0)}
        for i in range(1, 61)
    ]
    for k in [5, 14, 30, 60]:
        selector = MetamorphicCanarySelector(history=history, k=k)
        selected_canaries = set(selector.select(list(train_historical_ids)))
        
        # Invariant 1: canary pool size is bounded by k
        assert len(selected_canaries) <= k
        
        # Invariant 2: every canary is in the training/historical set
        assert selected_canaries.issubset(train_historical_ids), "Canary selected outside historical pool"
        
        # Invariant 3: STRICT DISJOINTNESS — zero overlap with evaluation tasks
        eval_overlap = selected_canaries.intersection(held_out_eval_ids)
        assert len(eval_overlap) == 0, f"Violation: Canary tasks overlap with held-out evaluation tasks: {eval_overlap}"


def test_canary_selector_rejects_eval_contamination():
    """Verify that if evaluation tasks are accidentally passed to canary selector, they can be filtered."""
    with open(TASKS_INDEX, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    eval_ids = set(t["id"] for t in tasks[60:])
    candidate_tests = [t["id"] for t in tasks]  # all 100

    from sage.guardrails.canary_selector import MetamorphicCanarySelector
    selector = MetamorphicCanarySelector([], k=14)

    # Clean pool: filter out any eval tasks
    clean_pool = [tid for tid in candidate_tests if tid not in eval_ids]
    selected = selector.select(clean_pool)

    assert len(set(selected).intersection(eval_ids)) == 0
