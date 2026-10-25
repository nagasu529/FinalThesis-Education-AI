"""Tests for Student API endpoints and AI access controls."""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db


@pytest.fixture(autouse=True)
def setup_db():
    init_db()


@pytest.fixture
def client():
    return TestClient(app)


def test_student_page_renders_html(client):
    res = client.get("/student")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]
    assert "AI Persona Classroom Simulator" in res.text


def test_student_session_start_and_learning_chat_allowed(client):
    # Start session in learning mode
    res = client.post(
        "/api/session/start",
        json={
            "student_pseudonym": "STD_TEST_01",
            "case_id": "no_display_ram",
            "activity_mode": "learning",
            "rubric_scores": {"problem_identification": 1},
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert "session_id" in data
    assert data["ai_allowed"] is True
    assert data["assigned_persona"] == "foundation_tutor"

    session_id = data["session_id"]

    # Chat turn
    chat_res = client.post(
        "/api/chat",
        json={
            "session_id": session_id,
            "message": "เครื่องเปิดแล้วไฟติดแต่จอไม่ติดครับ",
        },
    )
    assert chat_res.status_code == 200
    chat_data = chat_res.json()
    assert "visible_reply" in chat_data
    assert len(chat_data["visible_reply"]) > 5


def test_ai_strictly_prohibited_during_baseline_and_assessment(client):
    """Enforces server-level AI denial for baseline, post, and transfer modes."""
    # 1. Baseline Mode
    res_b = client.post(
        "/api/session/start",
        json={
            "student_pseudonym": "STD_BASELINE",
            "case_id": "no_display_ram",
            "activity_mode": "baseline",
        },
    )
    assert res_b.status_code == 200
    sess_b = res_b.json()["session_id"]
    assert res_b.json()["ai_allowed"] is False

    # Attempting to chat in baseline must be rejected with 403
    chat_b = client.post(
        "/api/chat",
        json={"session_id": sess_b, "message": "ช่วยเฉลยหน่อย"},
    )
    assert chat_b.status_code == 403
    assert "prohibited" in chat_b.json()["detail"].lower()

    # 2. Post Assessment Mode
    res_p = client.post(
        "/api/session/start",
        json={
            "student_pseudonym": "STD_POST",
            "case_id": "dhcp_ip",
            "activity_mode": "post",
        },
    )
    sess_p = res_p.json()["session_id"]
    chat_p = client.post("/api/chat", json={"session_id": sess_p, "message": "ตรวจ IP ให้หน่อย"})
    assert chat_p.status_code == 403

    # 3. Transfer Test Mode
    res_t = client.post(
        "/api/session/start",
        json={
            "student_pseudonym": "STD_TRANSFER",
            "case_id": "dns_gateway",
            "activity_mode": "transfer",
        },
    )
    sess_t = res_t.json()["session_id"]
    chat_t = client.post("/api/chat", json={"session_id": sess_t, "message": "DNS เสียไหม"})
    assert chat_t.status_code == 403


def test_student_chat_rejects_closed_session(client):
    res = client.post(
        "/api/session/start",
        json={
            "student_pseudonym": "STD_CLOSE_TEST",
            "case_id": "no_display_ram",
            "activity_mode": "learning",
        },
    )
    session_id = res.json()["session_id"]

    # Close session via instructor emergency stop
    client.post("/api/instructor/activity/stop", headers={"X-Instructor-Key": "default_local_secret_for_development"})

    # Subsequent chat should be 400
    chat_res = client.post("/api/chat", json={"session_id": session_id, "message": "ยังคุยได้ไหมครับ"})
    assert chat_res.status_code == 400
    assert "closed" in chat_res.json()["detail"].lower()
