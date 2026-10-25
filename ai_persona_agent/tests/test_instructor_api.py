"""Tests for Instructor control surface, authorization, and override."""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db
from app.settings import settings


@pytest.fixture(autouse=True)
def setup_db():
    init_db()


@pytest.fixture
def client():
    return TestClient(app)


def test_instructor_page_renders_html(client):
    res = client.get("/instructor")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]
    assert "Instructor Dashboard" in res.text


def test_instructor_endpoints_require_authorization(client):
    res = client.get("/api/instructor/sessions")
    assert res.status_code == 401


def test_instructor_activity_lifecycle_and_monitoring(client):
    headers = {"X-Instructor-Key": settings.session_secret_key}

    # 1. Open Activity
    open_res = client.post(
        "/api/instructor/activity/open",
        json={"case_id": "no_display_ram", "activity_mode": "learning"},
        headers=headers,
    )
    assert open_res.status_code == 200
    assert open_res.json()["status"] == "active"

    # 2. Student starts session
    client.post(
        "/api/session/start",
        json={"student_pseudonym": "STD_MONITOR", "case_id": "no_display_ram", "activity_mode": "learning"},
    )

    # 3. Instructor monitors sessions
    list_res = client.get("/api/instructor/sessions", headers=headers)
    assert list_res.status_code == 200
    sessions = list_res.json()
    assert len(sessions) >= 1
    assert any(s["student_pseudonym"] == "STD_MONITOR" for s in sessions)

    # Ensure no secrets or raw PII leaked in instructor view
    for s in sessions:
        assert "password" not in s
        assert "api_key" not in s

    # 4. Emergency Stop
    stop_res = client.post("/api/instructor/activity/stop", headers=headers)
    assert stop_res.status_code == 200
    assert stop_res.json()["stopped_count"] >= 1


def test_instructor_teacher_override_with_reason(client):
    headers = {"X-Instructor-Key": settings.session_secret_key}

    override_res = client.post(
        "/api/instructor/override",
        json={
            "student_pseudonym": "STD_OVERRIDE_01",
            "assigned_persona": "technician",
            "reason": "ผู้เรียนมีพื้นฐานทฤษฎีแน่นแล้ว ต้องการฝึกทักษะการตรวจสอบเชิงปฏิบัติการ",
        },
        headers=headers,
    )
    assert override_res.status_code == 200
    assert override_res.json()["assigned_persona"] == "technician"

    # When student starts session, the overridden persona must be assigned
    sess_res = client.post(
        "/api/session/start",
        json={
            "student_pseudonym": "STD_OVERRIDE_01",
            "case_id": "dhcp_ip",
            "activity_mode": "learning",
        },
    )
    assert sess_res.json()["assigned_persona"] == "technician"
