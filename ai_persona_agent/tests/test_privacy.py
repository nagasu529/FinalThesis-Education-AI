"""Tests for Privacy Protection and Secret Leakage Prevention in Persistence."""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models import Base
from app.repository import SessionRepository, MessageRepository
from app.guardrails import GuardrailChecker


@pytest.fixture
def privacy_db(tmp_path):
    db_file = tmp_path / "privacy_test.db"
    db_url = f"sqlite:///{db_file}"
    engine = create_engine(db_url, connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()
    try:
        yield session, db_file
    finally:
        session.close()


def test_student_pii_and_secrets_never_persisted_in_db_bytes(privacy_db):
    """Verifies that secrets (API keys) and sensitive PII are sanitized before storage,

    and the raw bytes of the SQLite database do NOT contain the plaintext secrets.
    """
    session, db_file = privacy_db
    session_repo = SessionRepository(session)
    msg_repo = MessageRepository(session)
    guardrail = GuardrailChecker()

    session_repo.create_session(
        session_id="sess_privacy_01",
        student_pseudonym="STD_99",
        case_id="no_display_ram_v1.0",
        assigned_persona="technician",
        activity_mode="persona_guided",
    )

    sensitive_api_key = "sk-proj-SUPER_SECRET_KEY_1234567890abcdefghijklmnopqrstuvwxyz"
    sensitive_student_id = "65123456789"
    sensitive_email = "student_confidential@university.ac.th"
    sensitive_phone = "081-987-6543"

    input_text = (
        f"สวัสดีครับ รหัสนักศึกษา {sensitive_student_id} อีเมล {sensitive_email} "
        f"เบอร์โทร {sensitive_phone} นี่คือคีย์ {sensitive_api_key}"
    )

    # Sanitize input before persisting
    sanitized_text, incidents = guardrail.sanitize_input(input_text)

    # Must be redacted
    assert sensitive_api_key not in sanitized_text
    assert sensitive_student_id not in sanitized_text
    assert sensitive_email not in sanitized_text
    assert sensitive_phone not in sanitized_text

    # Save to message repository
    msg_repo.add_message(
        session_id="sess_privacy_01",
        role="student",
        visible_content=sanitized_text,
        raw_content=sanitized_text,  # even raw persistence must not store plaintext leaked keys
        prompt_version="v1.0",
        prompt_hash="dummy_hash",
        case_version="v1.0",
        case_hash="dummy_case_hash",
        model_requested="gpt-6.1-sol",
        model_reported="gpt-6.1-sol",
        reasoning_effort="medium",
        safety_flags='["pii_detected", "secret_redacted"]',
    )
    session.commit()

    # Read binary bytes of the SQLite DB file
    with open(db_file, "rb") as f:
        db_bytes = f.read()

    # Plaintext secrets and identifiers must be 100% absent from SQLite binary bytes
    assert sensitive_api_key.encode("utf-8") not in db_bytes
    assert sensitive_student_id.encode("utf-8") not in db_bytes
    assert sensitive_email.encode("utf-8") not in db_bytes
    assert sensitive_phone.encode("utf-8") not in db_bytes
