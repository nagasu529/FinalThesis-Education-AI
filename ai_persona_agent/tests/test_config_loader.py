import pytest

from app.config_loader import ConfigurationError, load_prompt_bundle, sha256_text
from app.domain import PersonaId


def test_sha256_text_stability_and_normalization():
    """Hash helper must normalize CRLF to LF and trim line trailing whitespace for reproducible hashes."""
    text1 = "line 1  \r\nline 2\r\n"
    text2 = "line 1\nline 2\n"
    hash1 = sha256_text(text1)
    hash2 = sha256_text(text2)
    assert hash1 == hash2
    assert len(hash1) == 64
    assert isinstance(hash1, str)


def test_load_prompt_bundle_all_personas():
    """All three pedagogical personas must load prompt v1.0 bundles successfully."""
    for persona_id in PersonaId:
        bundle = load_prompt_bundle(persona_id, version="v1.0")
        assert bundle.persona_id == persona_id
        assert bundle.prompt_version == "v1.0"
        assert len(bundle.shared_policy) > 100
        assert len(bundle.persona_policy) > 100
        assert len(bundle.combined_prompt) > 200
        assert bundle.bundle_hash == sha256_text(bundle.combined_prompt)


def test_prompt_bundle_contains_required_pedagogical_patterns():
    """Verify specific required patterns per persona from research methodology."""
    # Foundation Tutor: Explain -> Example -> Check
    tutor_bundle = load_prompt_bundle(PersonaId.FOUNDATION_TUTOR, version="v1.0")
    assert "Explain" in tutor_bundle.persona_policy
    assert "Example" in tutor_bundle.persona_policy
    assert "Check" in tutor_bundle.persona_policy

    # Technician: Observe -> Check -> Test -> Verify
    tech_bundle = load_prompt_bundle(PersonaId.TECHNICIAN, version="v1.0")
    assert "Observe" in tech_bundle.persona_policy
    assert "Check" in tech_bundle.persona_policy
    assert "Test" in tech_bundle.persona_policy
    assert "Verify" in tech_bundle.persona_policy

    # Troubleshooting Coach: Hypothesis -> Evidence -> Question -> Decision
    coach_bundle = load_prompt_bundle(PersonaId.TROUBLESHOOTING_COACH, version="v1.0")
    assert "Hypothesis" in coach_bundle.persona_policy
    assert "Evidence" in coach_bundle.persona_policy
    assert "Question" in coach_bundle.persona_policy
    assert "Decision" in coach_bundle.persona_policy


def test_shared_policy_contains_critical_guardrail_rules():
    """Shared policy must include research integrity, hardware safety, and privacy rules."""
    bundle = load_prompt_bundle(PersonaId.FOUNDATION_TUTOR, version="v1.0")
    shared = bundle.shared_policy
    assert "hardware safety" in shared.lower() or "ความปลอดภัย" in shared or "ตัดไฟ" in shared
    assert "root cause" in shared.lower() or "สาเหตุ" in shared
    assert "pii" in shared.lower() or "ส่วนบุคคล" in shared
    assert "instructor" in shared.lower() or "ผู้สอน" in shared


def test_load_prompt_bundle_fails_closed_on_missing_or_invalid_version():
    """Loading unknown prompt version or invalid persona file must fail closed with ConfigurationError."""
    with pytest.raises(ConfigurationError):
        load_prompt_bundle(PersonaId.FOUNDATION_TUTOR, version="v999.0")
