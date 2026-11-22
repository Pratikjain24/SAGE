"""Tests for Matched Delta P(T) Evaluation Design.

Verifies:
1. ExperimentConfig supports eval_initial_state.
2. ExperimentRunner._evaluate_initial_held_out executes tasks under cycle=-1 with initial unevolved state S0.
3. Final cycle metrics include p0_test and matched_delta_p = P_test(S_T) - P_test(S_0).
4. TaskLoader.calculate_generalization_gap correctly incorporates matched p0_eval and exposes matched_delta_p.
5. Invariance against Cycle-0 train/test split difficulty confounding.
"""

import json
from pathlib import Path
from unittest.mock import MagicMock, patch
import pytest

from sage.config.models import ExperimentConfig, TaskConfig
from sage.environment.task_loader import TaskLoader, GeneralizationGapReport
from sage.runner.experiment import ExperimentOrchestrator


def test_experiment_config_eval_initial_state_default_and_custom():
    """Verify eval_initial_state field in ExperimentConfig."""
    cfg_default = ExperimentConfig()
    assert hasattr(cfg_default, "eval_initial_state")
    assert cfg_default.eval_initial_state is False

    cfg_active = ExperimentConfig(eval_initial_state=True)
    assert cfg_active.eval_initial_state is True


def test_task_loader_generalization_gap_matched_delta_p():
    """Verify calculate_generalization_gap computes matched Delta P on eval tasks."""
    # Archetype G4 values from Kaggle study:
    # Train: p0=0.520, pT=0.520 -> delta_p_evolve = 0.000
    # Test (matched): p0=0.550, pT=0.750 -> matched delta_p = +0.200
    report = TaskLoader.calculate_generalization_gap(
        p0_evolve=0.520,
        pT_evolve=0.520,
        p0_eval=0.550,
        pT_eval=0.750,
        group="G4",
        n_evolve=60,
        n_eval=40,
    )

    assert isinstance(report, GeneralizationGapReport)
    assert pytest.approx(report.delta_p_eval, abs=1e-4) == 0.200
    report_dict = report.to_dict()
    assert "matched_delta_p" in report_dict
    assert report_dict["matched_delta_p"] == 0.200
    assert report_dict["delta_p_eval"] == 0.200

    # Ensure it differs from cross-split delta (0.750 - 0.520 = 0.230)
    cross_split_delta = 0.750 - 0.520
    assert report_dict["matched_delta_p"] != pytest.approx(cross_split_delta, abs=1e-4)


def test_evaluate_initial_held_out_mechanism(tmp_path):
    """Verify _evaluate_initial_held_out runs test tasks at cycle -1 with S0."""
    cfg = ExperimentConfig(eval_initial_state=True, cycles=1, seeds=[42], groups=["G1"])
    mock_loader = MagicMock(spec=TaskLoader)
    runner = ExperimentOrchestrator(config=cfg, task_loader=mock_loader)

    # Mock agent, writer, scorer, cycle_manager
    agent_mock = MagicMock()
    writer_mock = MagicMock()
    scorer_mock = MagicMock()
    cycle_mgr_mock = MagicMock()

    test_tasks = [
        TaskConfig(id="task_test_001", type="bug_fix", repo="repo_1", prompt="Solve test 1"),
        TaskConfig(id="task_test_002", type="bug_fix", repo="repo_2", prompt="Solve test 2"),
    ]

    completed_tasks = set()
    task_end_results = {}

    # Mock _execute_single_task to return alternating success
    def fake_execute(task, seed, group, cycle, agent, run_name, run_dir, writer, scorer, task_idx, total_tasks):
        assert cycle == -1, f"Expected cycle -1 for initial S0 evaluation, got {cycle}"
        success = (task.id == "task_test_001")
        entry = {"task_id": task.id, "success": success, "cycle": cycle, "group": group, "seed": seed}
        key = (seed, group, cycle, task.id)
        return entry, [], key

    runner._execute_single_task = MagicMock(side_effect=fake_execute)

    s0_rate = runner._evaluate_initial_held_out(
        seed=42,
        group="G1",
        agent=agent_mock,
        run_name="test_s0_run",
        run_dir=tmp_path,
        writer=writer_mock,
        scorer=scorer_mock,
        test_tasks=test_tasks,
        completed_tasks=completed_tasks,
        task_end_results=task_end_results,
        cycle_manager=cycle_mgr_mock,
    )

    # 1 pass out of 2 tasks -> 0.5
    assert pytest.approx(s0_rate, abs=1e-4) == 0.500
    assert (42, "G1", -1, "task_test_001") in completed_tasks
    assert (42, "G1", -1, "task_test_002") in completed_tasks
    assert len(completed_tasks) == 2


def test_matched_delta_p_final_cycle_metric_attachment(tmp_path):
    """Verify that when eval_initial_state is enabled, matched_delta_p is recorded in final cycle."""
    cfg = ExperimentConfig(
        eval_initial_state=True,
        cycles=2,
        seeds=[42],
        groups=["G7"],
        output_dir=str(tmp_path),
        test_split=0.4,
    )
    mock_loader = MagicMock(spec=TaskLoader)
    runner = ExperimentOrchestrator(config=cfg, task_loader=mock_loader, runs_dir=tmp_path)

    # Prepare dummy test tasks and train tasks
    train_tasks = [TaskConfig(id=f"train_{i}", type="bug_fix", repo="repo", prompt="train") for i in range(3)]
    test_tasks = [TaskConfig(id=f"test_{i}", type="bug_fix", repo="repo", prompt="test") for i in range(2)]

    runner.task_loader.split_tasks.return_value = (train_tasks, test_tasks)
    runner.task_loader.calculate_generalization_gap = TaskLoader.calculate_generalization_gap

    # Mock _evaluate_initial_held_out to return 0.575 (G7 Kaggle baseline)
    runner._evaluate_initial_held_out = MagicMock(return_value=0.575)

    # Mock _execute_cycle to return metrics for cycle 0 and cycle 1
    cycle_metrics = [
        {"seed": 42, "group": "G7", "cycle": 0, "success_rate": 0.547, "test_eval": False},
        {"seed": 42, "group": "G7", "cycle": 1, "success_rate": 0.735, "test_eval": True},
    ]

    def fake_execute_cycle(**kwargs):
        cycle = kwargs["cycle"]
        return dict(cycle_metrics[cycle]), [], {}

    runner._create_agent = MagicMock()
    runner._execute_cycle = MagicMock(side_effect=fake_execute_cycle)
    runner._cleanup_between_seeds = MagicMock()

    with patch("sage.runner.experiment.HiddenScorer") as mock_scorer_cls, \
         patch("sage.runner.experiment.TrajectoryWriter") as mock_writer_cls:

        mock_writer_cls.return_value = MagicMock()
        mock_scorer_cls.return_value = MagicMock()

        runner.run_experiment(run_id="test_matched_delta_p_run")

    metrics_file = tmp_path / "test_matched_delta_p_run" / "results" / "cycle_metrics.json"
    assert metrics_file.exists(), "cycle_metrics.json must be created"

    metrics = json.loads(metrics_file.read_text(encoding="utf-8"))
    assert len(metrics) == 2

    # Cycle 0 should not have p0_test or matched_delta_p
    c0_entry = next(m for m in metrics if m["cycle"] == 0)
    assert "p0_test" not in c0_entry

    # Cycle 1 (final) must have p0_test and matched_delta_p
    c1_entry = next(m for m in metrics if m["cycle"] == 1)
    assert "p0_test" in c1_entry
    assert pytest.approx(c1_entry["p0_test"], abs=1e-4) == 0.575
    assert "matched_delta_p" in c1_entry
    # 0.735 - 0.575 = +0.160
    assert pytest.approx(c1_entry["matched_delta_p"], abs=1e-4) == 0.160
