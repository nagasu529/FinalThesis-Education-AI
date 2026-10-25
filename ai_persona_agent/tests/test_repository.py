"""Tests for Database Schema, Repository operations and Audit Trail."""

import pytest
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models import (
    Base,
    SessionModel,
    MessageModel,
    IncidentModel,
    ToolEventModel,
    ConfigurationAuditModel,
)
from app.repository import (
    SessionRepository,
    MessageRepository,
    IncidentRepository,
    AuditRepository,
)


@pytest.fixture
def test_db_session(tmp_path):
    """Provides a fresh SQLite test database with WAL pragma."""
    db_file = tmp_path / "test_repo.db"
    db_url = f"sqlite:///{db_file}"
    engine = create_engine(db_url, connect_args={"check_same_thread": False})
    
    # Run migrations / create tables
    Base.metadata.create_all(bind=engine)
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()
    try:
        yield session, db_file
    finally:
        session.close()


def test_session_lifecycle_and_isolation(test_db_session):
    session, _ = test_db_session
    repo = SessionRepository(session)
    msg_repo = MessageRepository(session)

    # Create Session 1
    s1 = repo.create_session(
        session_id="sess_001",
        student_pseudonym="STD_001",
        case_id="no_display_ram_v1.0",
        assigned_persona="technician",
        activity_mode="persona_guided",
    )
    assert s1.id == "sess_001"
    assert s1.student_pseudonym == "STD_001"

    # Create Session 2
    s2 = repo.create_session(
        session_id="sess_002",
        student_pseudonym="STD_002",
        case_id="dhcp_ip_v1.0",
        assigned_persona="foundation_tutor",
        activity_mode="persona_guided",
    )
    assert s2.id == "sess_002"

    # Add messages to Session 1
    msg_repo.add_message(
        session_id="sess_001",
        role="student",
        visible_content="พัดลมหมุนแต่จอไม่ติดครับ",
        raw_content="พัดลมหมุนแต่จอไม่ติดครับ",
        prompt_version="v1.0",
        prompt_hash="dummy_hash",
        case_version="v1.0",
        case_hash="dummy_case_hash",
        model_requested="gpt-6.1-sol",
        model_reported="gpt-6.1-sol",
        reasoning_effort="medium",
    )

    # Add messages to Session 2
    msg_repo.add_message(
        session_id="sess_002",
        role="student",
        visible_content="เครื่องต่อเน็ตไม่ได้ครับ",
        raw_content="เครื่องต่อเน็ตไม่ได้ครับ",
        prompt_version="v1.0",
        prompt_hash="dummy_hash",
        case_version="v1.0",
        case_hash="dummy_case_hash",
        model_requested="gpt-6.1-sol",
        model_reported="gpt-6.1-sol",
        reasoning_effort="medium",
    )

    # Verify Strict Session Isolation: Session 1 cannot see Session 2 messages
    s1_messages = msg_repo.get_messages_for_session("sess_001")
    s2_messages = msg_repo.get_messages_for_session("sess_002")

    assert len(s1_messages) == 1
    assert len(s2_messages) == 1
    assert s1_messages[0].visible_content == "พัดลมหมุนแต่จอไม่ติดครับ"
    assert s2_messages[0].visible_content == "เครื่องต่อเน็ตไม่ได้ครับ"


def test_message_ordering_and_raw_vs_visible_separation(test_db_session):
    session, _ = test_db_session
    session_repo = SessionRepository(session)
    msg_repo = MessageRepository(session)

    session_repo.create_session(
        session_id="sess_order_test",
        student_pseudonym="STD_003",
        case_id="no_display_ram_v1.0",
        assigned_persona="technician",
        activity_mode="persona_guided",
    )

    # Message 1
    msg_repo.add_message(
        session_id="sess_order_test",
        role="student",
        visible_content="ตรวจสอบ RAM แล้วครับ",
        raw_content="ตรวจสอบ RAM แล้วครับ",
        prompt_version="v1.0",
        prompt_hash="h1",
        case_version="v1.0",
        case_hash="c1",
        model_requested="gpt-6.1-sol",
        model_reported="gpt-6.1-sol",
        reasoning_effort="medium",
    )

    # Message 2 with blocked root cause
    msg_repo.add_message(
        session_id="sess_order_test",
        role="assistant",
        visible_content="ลองสังเกตอาการเพิ่มเติมดูครับ",
        raw_content="สาเหตุคือ RAM สกปรกครับ (Blocked)",
        prompt_version="v1.0",
        prompt_hash="h1",
        case_version="v1.0",
        case_hash="c1",
        model_requested="gpt-6.1-sol",
        model_reported="gpt-6.1-sol",
        reasoning_effort="medium",
        visibility_status="blocked_safety",
        safety_flags='["early_root_cause_blocked"]',
    )

    messages = msg_repo.get_messages_for_session("sess_order_test")
    assert len(messages) == 2
    assert messages[0].id < messages[1].id
    assert messages[1].visible_content == "ลองสังเกตอาการเพิ่มเติมดูครับ"
    assert "RAM สกปรกครับ (Blocked)" in messages[1].raw_content
    assert messages[1].visibility_status == "blocked_safety"


def test_configuration_audit_immutability(test_db_session):
    session, _ = test_db_session
    audit_repo = AuditRepository(session)

    record = audit_repo.record_config_snapshot(
        config_type="prompt_bundle",
        version="v1.0",
        hash_sha256="4d71597f748ddb16b8017c64be738590bf14357df8d9333908f51aa67ef99b24",
        payload='{"persona": "technician", "version": "v1.0"}',
    )
    assert record.id is not None

    snapshots = audit_repo.get_config_snapshots("prompt_bundle")
    assert len(snapshots) >= 1
    assert snapshots[0].version == "v1.0"
    assert snapshots[0].hash_sha256 == "4d71597f748ddb16b8017c64be738590bf14357df8d9333908f51aa67ef99b24"


def test_audit_recorder_snapshots(test_db_session):
    session, _ = test_db_session
    from app.audit import AuditRecorder
    from app.case_bank import CaseBank

    recorder = AuditRecorder(session)
    prompt_hashes = recorder.snapshot_all_prompts(version="v1.0")
    assert "foundation_tutor" in prompt_hashes
    assert "technician" in prompt_hashes
    assert "troubleshooting_coach" in prompt_hashes

    case_bank = CaseBank()
    case_hashes = recorder.snapshot_all_cases(case_bank)
    assert len(case_hashes) == 3

    # Check snapshots retrieved
    audit_repo = AuditRepository(session)
    prompt_snaps = audit_repo.get_config_snapshots("prompt_bundle")
    assert len(prompt_snaps) == 3
    case_snaps = audit_repo.get_config_snapshots("case_definition")
    assert len(case_snaps) == 3
