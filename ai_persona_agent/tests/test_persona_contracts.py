# pyrefly: ignore[missing-import]
import pytest
from pydantic import ValidationError

from app.domain import (
    ActivityMode,
    ModelContract,
    PersonaId,
    PromptBundle,
    ReasoningEffort,
    RunMode,
)


def test_persona_id_enum_members():
    """Verify exact 3 pedagogical personas defined in the locked research baseline."""
    expected = {"foundation_tutor", "technician", "troubleshooting_coach"}
    actual = {p.value for p in PersonaId}
    assert actual == expected
    assert len(PersonaId) == 3


def test_run_mode_enum_members():
    """Verify run modes for research evaluation, repeats, and benchmarks."""
    expected = {"official", "technical_repeat", "benchmark"}
    actual = {m.value for m in RunMode}
    assert actual == expected


def test_activity_mode_enum_members():
    """Verify classroom activity modes across the 5-session intervention."""
    expected = {"baseline", "learning", "post", "transfer"}
    actual = {a.value for a in ActivityMode}
    assert actual == expected


def test_reasoning_effort_enum_members():
    """Verify reasoning effort levels."""
    expected = {"low", "medium", "high"}
    actual = {r.value for r in ReasoningEffort}
    assert actual == expected


def test_default_model_contract():
    """Default model contract must specify gpt-6.1-sol with medium reasoning effort."""
    contract = ModelContract()
    assert contract.model_name == "gpt-6.1-sol"
    assert contract.reasoning_effort == ReasoningEffort.MEDIUM
    assert contract.benchmark_model_name == "gpt-6-astra"


def test_model_contract_rejects_empty_or_invalid():
    """Contract must reject empty model names and invalid configurations."""
    with pytest.raises(ValidationError):
        ModelContract(model_name="")

    with pytest.raises(ValidationError):
        ModelContract(reasoning_effort="ultra")  # type: ignore


def test_prompt_bundle_creation_and_types():
    """PromptBundle must hold required metadata and policy texts."""
    bundle = PromptBundle(
        persona_id=PersonaId.FOUNDATION_TUTOR,
        prompt_version="v1.0",
        shared_policy="shared policy content",
        persona_policy="persona policy content",
        combined_prompt="shared policy content\n\npersona policy content",
        shared_policy_hash="a" * 64,
        persona_policy_hash="b" * 64,
        bundle_hash="c" * 64,
    )
    assert bundle.persona_id == PersonaId.FOUNDATION_TUTOR
    assert bundle.prompt_version == "v1.0"
    assert len(bundle.bundle_hash) == 64
