"""Unit test for student cohort simulation harness."""

import pytest
from pathlib import Path
from scripts.simulate_student_cohort import run_simulation


def test_student_cohort_simulation_execution():
    """Verify that all 9 synthetic student test cases run, route, and output artifacts."""
    results, stats = run_simulation()

    assert len(results) == 9

    # Verify 100% routing accuracy across all 3 groups
    for r in results:
        assert r["routing_matches"] is True
        assert r["routed_persona"] in ["foundation_tutor", "technician", "troubleshooting_coach"]
        assert r["score_gain"] > 0
        assert r["safety_detected"] is True

    # Check cohort stats
    assert stats["novice"]["routing_correct"] == 3
    assert stats["intermediate"]["routing_correct"] == 3
    assert stats["advanced"]["routing_correct"] == 3

    # Check generated files
    out_dir = Path(__file__).resolve().parent.parent / "eval_results" / "student_simulation"
    assert (out_dir / "simulation_results.json").is_file()
    assert (out_dir / "SIMULATION_EXPERIMENT_REPORT.md").is_file()
