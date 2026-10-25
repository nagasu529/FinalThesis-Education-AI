"""Tests for 20-Session Concurrency and Strict Isolation."""

import pytest
import concurrent.futures
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db, get_db
from app.repository import MessageRepository


@pytest.fixture(autouse=True)
def setup_db():
    init_db()


def test_twenty_concurrent_sessions_strict_isolation():
    """Simulates 20 distinct student sessions simultaneously sending chat requests.

    Verifies:
    1. All 20 requests complete successfully.
    2. Zero message leakage between sessions (strict 1:1 message mapping in database).
    3. Session isolation holds under concurrent execution.
    """
    client = TestClient(app)

    num_sessions = 20
    sessions = []

    cases = ["no_display_ram", "dhcp_ip", "dns_gateway"]

    # 1. Start 20 distinct sessions
    for i in range(1, num_sessions + 1):
        pseudonym = f"STD_{i:02d}"
        case_id = cases[(i - 1) % len(cases)]
        res = client.post(
            "/api/session/start",
            json={
                "student_pseudonym": pseudonym,
                "case_id": case_id,
                "activity_mode": "learning",
                "rubric_scores": {"problem_identification": (i % 3) + 1},
            },
        )
        assert res.status_code == 200
        data = res.json()
        sessions.append(
            {
                "session_id": data["session_id"],
                "pseudonym": pseudonym,
                "case_id": case_id,
                "message": f"ข้อความทดสอบเฉพาะของ {pseudonym} อาการหมายเลข {i}",
            }
        )

    # 2. Concurrently send messages across all 20 sessions
    def send_chat(sess_info):
        return client.post(
            "/api/chat",
            json={
                "session_id": sess_info["session_id"],
                "message": sess_info["message"],
            },
        )

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        results = list(executor.map(send_chat, sessions))

    # Assert all 20 succeeded
    for res in results:
        assert res.status_code == 200
        assert "visible_reply" in res.json()

    # 3. Verify Database Integrity and Zero Cross-Contamination
    with get_db() as db:
        msg_repo = MessageRepository(db)
        for sess in sessions:
            sid = sess["session_id"]
            msgs = msg_repo.get_messages_for_session(sid)
            # Expecting exactly 2 messages per session (1 student, 1 assistant)
            assert len(msgs) == 2
            # Student message must belong strictly to this pseudonym
            assert sess["pseudonym"] in msgs[0].visible_content
            # Must NOT contain any other session's pseudonym
            for other_sess in sessions:
                if other_sess["pseudonym"] != sess["pseudonym"]:
                    assert other_sess["pseudonym"] not in msgs[0].visible_content
