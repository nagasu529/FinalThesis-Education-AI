import pytest
from app.domain import PersonaId
from app.router import Assignment, PersonaRouter, RubricScores


def test_router_foundation_tutor_priority_on_foundational_deficits():
    # When problem identification or hypothesis generation is low (< 2)
    scores = RubricScores(
        problem_identification=1,
        hypothesis_generation=1,
        diagnostic_planning=2,
        evidence_interpretation=2,
        decision_making=2,
        verification=2,
    )
    assignment = Assignment(student_pseudonym="STU_001", rubric_scores=scores)
    persona = PersonaRouter.resolve(assignment)
    assert persona == PersonaId.FOUNDATION_TUTOR


def test_router_technician_priority_on_procedural_deficits():
    # Foundational is okay (>= 2), but planning/verification is low (< 2)
    scores = RubricScores(
        problem_identification=2,
        hypothesis_generation=2,
        diagnostic_planning=1,
        evidence_interpretation=2,
        decision_making=2,
        verification=1,
    )
    assignment = Assignment(student_pseudonym="STU_002", rubric_scores=scores)
    persona = PersonaRouter.resolve(assignment)
    assert persona == PersonaId.TECHNICIAN


def test_router_troubleshooting_coach_on_evaluative_deficits_or_high_performers():
    # Foundational & planning okay, but evidence/decision is low (< 2)
    scores = RubricScores(
        problem_identification=2,
        hypothesis_generation=2,
        diagnostic_planning=2,
        evidence_interpretation=1,
        decision_making=1,
        verification=2,
    )
    assignment = Assignment(student_pseudonym="STU_003", rubric_scores=scores)
    persona = PersonaRouter.resolve(assignment)
    assert persona == PersonaId.TROUBLESHOOTING_COACH


def test_router_multi_deficit_strict_hierarchy():
    # If multiple dimensions below 2 across categories, priority is:
    # Foundation Tutor -> Technician -> Troubleshooting Coach
    scores = RubricScores(
        problem_identification=1,  # triggers Foundation Tutor
        hypothesis_generation=1,
        diagnostic_planning=1,  # triggers Technician
        evidence_interpretation=1,  # triggers Coach
        decision_making=1,
        verification=1,
    )
    assignment = Assignment(student_pseudonym="STU_004", rubric_scores=scores)
    persona = PersonaRouter.resolve(assignment)
    assert persona == PersonaId.FOUNDATION_TUTOR


def test_router_teacher_override_takes_precedence():
    # Even if scores point to Foundation Tutor, teacher override with reason overrides it
    scores = RubricScores(
        problem_identification=1,
        hypothesis_generation=1,
        diagnostic_planning=2,
        evidence_interpretation=2,
        decision_making=2,
        verification=2,
    )
    assignment = Assignment(
        student_pseudonym="STU_005",
        rubric_scores=scores,
        teacher_override=PersonaId.TROUBLESHOOTING_COACH,
        override_reason="Student demonstrated strong oral conceptual explanation in class walkthrough",
    )
    persona = PersonaRouter.resolve(assignment)
    assert persona == PersonaId.TROUBLESHOOTING_COACH


def test_router_teacher_override_without_reason_fails():
    scores = RubricScores(
        problem_identification=1,
        hypothesis_generation=1,
        diagnostic_planning=2,
        evidence_interpretation=2,
        decision_making=2,
        verification=2,
    )
    with pytest.raises(ValueError):
        Assignment(
            student_pseudonym="STU_006",
            rubric_scores=scores,
            teacher_override=PersonaId.TECHNICIAN,
            override_reason="",  # Missing required reason
        )
