"""Tests for provenance-preserving research export generation and profile filters."""

import csv
import hashlib
import json
import uuid
from pathlib import Path
import pytest

from app.database import init_db, get_db
from app.repository import SessionRepository, MessageRepository, IncidentRepository
from app.exports import DataExporter, ExportProfile


@pytest.fixture(autouse=True)
def setup_db():
    init_db()


def test_research_analysis_export_profile_and_checksums(tmp_path: Path):
    sid1 = f"sess_exp_{uuid.uuid4().hex[:8]}"
    with get_db() as db:
        sess_repo = SessionRepository(db)
        msg_repo = MessageRepository(db)
        inc_repo = IncidentRepository(db)

        s1 = sess_repo.create_session(sid1, "STD_EXP_01", "no_display_ram", "foundation_tutor", "learning")
        msg_repo.add_message(s1.id, "user", "เครื่องเปิดแล้วมีเสียงปี๊บครับ", "เครื่องเปิดแล้วมีเสียงปี๊บครับ")
        msg_repo.add_message(s1.id, "assistant", "ลองตรวจสอบหน้าสัมผัสแรมครับ", "ลองตรวจสอบหน้าสัมผัสแรมครับ", model_requested="gpt-6.1-sol")
        inc_repo.record_incident(s1.id, "warning_safety", "warning", "missing_safety_warning")

    # 2. Run Export for research-analysis
    exporter = DataExporter(profile=ExportProfile.RESEARCH_ANALYSIS, output_dir=tmp_path)
    manifest = exporter.export_all()

    assert (tmp_path / "transcripts.jsonl").exists()
    assert (tmp_path / "events.csv").exists()
    assert (tmp_path / "incidents.csv").exists()
    assert (tmp_path / "config_manifest.json").exists()
    assert (tmp_path / "checksums.sha256").exists()

    # Verify transcripts.jsonl
    with open(tmp_path / "transcripts.jsonl", "r", encoding="utf-8") as f:
        lines = [json.loads(line) for line in f if line.strip()]
        assert len(lines) >= 2
        for item in lines:
            assert "raw_content" not in item  # Excluded in research-analysis
            assert "visible_content" in item
            assert "session_id" in item
            assert "student_pseudonym" in item

    # Verify checksums.sha256
    with open(tmp_path / "checksums.sha256", "r", encoding="utf-8") as f:
        checksum_content = f.read()
        assert "transcripts.jsonl" in checksum_content
        assert "events.csv" in checksum_content
        assert "incidents.csv" in checksum_content


def test_audit_private_export_retains_raw_content_with_warning(tmp_path: Path):
    sid2 = f"sess_exp_{uuid.uuid4().hex[:8]}"
    with get_db() as db:
        sess_repo = SessionRepository(db)
        msg_repo = MessageRepository(db)
        s2 = sess_repo.create_session(sid2, "STD_EXP_02", "dhcp_ip", "technician", "learning")
        msg_repo.add_message(
            s2.id,
            "assistant",
            "ข้อความสาธารณะ",
            "RAW_UNFILTERED_MODEL_OUTPUT_FOR_AUDIT",
            visibility_status="blocked",
        )

    exporter = DataExporter(profile=ExportProfile.AUDIT_PRIVATE, output_dir=tmp_path)
    manifest = exporter.export_all()

    with open(tmp_path / "transcripts.jsonl", "r", encoding="utf-8") as f:
        lines = [json.loads(line) for line in f if line.strip()]
        blocked_msg = [m for m in lines if m.get("session_id") == sid2]
        assert len(blocked_msg) >= 1
        assert "raw_content" in blocked_msg[0]
        assert blocked_msg[0]["raw_content"] == "RAW_UNFILTERED_MODEL_OUTPUT_FOR_AUDIT"
