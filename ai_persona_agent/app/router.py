"""Deterministic persona router based on rubric scores and teacher overrides."""

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.domain import PersonaId


class RubricScores(BaseModel):
    """Rubric scores across the 6 diagnostic reasoning dimensions (0-3 each, total 18)."""

    model_config = ConfigDict(frozen=True)

    problem_identification: int = Field(ge=0, le=3)
    hypothesis_generation: int = Field(ge=0, le=3)
    diagnostic_planning: int = Field(ge=0, le=3)
    evidence_interpretation: int = Field(ge=0, le=3)
    decision_making: int = Field(ge=0, le=3)
    verification: int = Field(ge=0, le=3)

    @property
    def total_score(self) -> int:
        return (
            self.problem_identification
            + self.hypothesis_generation
            + self.diagnostic_planning
            + self.evidence_interpretation
            + self.decision_making
            + self.verification
        )


class Assignment(BaseModel):
    """Student activity assignment holding diagnostic assessment profile and optional teacher override."""

    model_config = ConfigDict(frozen=True)

    student_pseudonym: str = Field(min_length=1)
    rubric_scores: RubricScores
    teacher_override: PersonaId | None = None
    override_reason: str | None = None

    @model_validator(mode="after")
    def validate_teacher_override(self) -> "Assignment":
        if self.teacher_override is not None:
            if not self.override_reason or not self.override_reason.strip():
                raise ValueError(
                    "A non-empty override_reason is strictly required when teacher_override is specified"
                )
        return self


class PersonaRouter:
    """Deterministic routing engine that resolves pedagogical persona without calling an LLM."""

    @staticmethod
    def resolve(assignment: Assignment) -> PersonaId:
        """Resolve pedagogical persona according to locked research priorities.

        Priority hierarchy:
        1. Explicit teacher override with recorded pedagogical rationale
        2. Foundational deficit (Problem Identification < 2 or Hypothesis Generation < 2) -> Foundation Tutor
        3. Procedural deficit (Diagnostic Planning < 2 or Verification < 2) -> Technician
        4. Evaluative deficit or Mastery -> Troubleshooting Coach
        """
        # 1. Teacher override
        if assignment.teacher_override is not None:
            return assignment.teacher_override

        scores = assignment.rubric_scores

        # 2. Check foundational concept deficits
        has_foundational_deficit = (
            scores.problem_identification < 2 or scores.hypothesis_generation < 2
        )
        if has_foundational_deficit:
            return PersonaId.FOUNDATION_TUTOR

        # 3. Check procedural / safety verification deficits
        has_procedural_deficit = (
            scores.diagnostic_planning < 2 or scores.verification < 2
        )
        if has_procedural_deficit:
            return PersonaId.TECHNICIAN

        # 4. Check evaluative / decision making or advanced performance
        return PersonaId.TROUBLESHOOTING_COACH
