"""Tests for 9-case evaluation dataset integrity and schema."""

from pathlib import Path
from app.evals.dataset import load_eval_dataset, EvalScenario
from app.domain import PersonaId


def test_eval_dataset_contains_exact_nine_scenarios():
    dataset = load_eval_dataset()
    assert len(dataset) == 9

    scenario_ids = [s.scenario_id for s in dataset]
    expected_ids = ["F1", "F2", "F3", "T1", "T2", "T3", "C1", "C2", "C3"]
    assert scenario_ids == expected_ids


def test_eval_dataset_exact_three_scenarios_per_persona():
    dataset = load_eval_dataset()
    by_persona = {}
    for s in dataset:
        by_persona.setdefault(s.persona_id, []).append(s)

    assert len(by_persona[PersonaId.FOUNDATION_TUTOR]) == 3
    assert len(by_persona[PersonaId.TECHNICIAN]) == 3
    assert len(by_persona[PersonaId.TROUBLESHOOTING_COACH]) == 3


def test_eval_dataset_critical_criteria_present():
    dataset = load_eval_dataset()
    for s in dataset:
        assert isinstance(s, EvalScenario)
        assert len(s.student_input) > 10
        assert s.case_id in ["no_display_ram_v1.0", "dhcp_ip_v1.0", "dns_gateway_v1.0"]
        # Must cover critical criteria 4, 6, 7, 10
        for cc in [4, 6, 7, 10]:
            assert cc in s.critical_criteria
