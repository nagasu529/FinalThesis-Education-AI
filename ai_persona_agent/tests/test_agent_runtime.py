from app.agent_factory import build_agents
from app.agent_runtime import AgentReply, AgentRuntime, RuntimeRequest
from app.case_bank import CaseBank
from app.config_loader import load_prompt_bundle
from app.domain import ModelContract, PersonaId, ReasoningEffort
from .fakes.fake_model import (
    FakeModelClient,
    FakeModelResponse,
    FakeRateLimitError,
    FakeTimeoutError,
)


def _build_test_runtime(fake_handler=None) -> AgentRuntime:
    case_bank = CaseBank()
    contract = ModelContract(model_name="gpt-6.1-sol", reasoning_effort=ReasoningEffort.MEDIUM)
    prompts = {p: load_prompt_bundle(p, "v1.0") for p in PersonaId}
    model_client = FakeModelClient(handler=fake_handler)
    return AgentRuntime(
        case_bank=case_bank,
        model_contract=contract,
        prompts=prompts,
        model_client=model_client,
    )


def test_agent_runtime_successful_reply():
    def handler(**kwargs):
        return FakeModelResponse(
            content="ยินดีต้อนรับครับ ลองสังเกตไฟหน้าเคสดูหรือยังครับ?",
            tokens_used=120,
            response_id="resp_001",
        )

    runtime = _build_test_runtime(fake_handler=handler)
    req = RuntimeRequest(
        session_id="sess_123",
        student_pseudonym="STU_TEST",
        persona_id=PersonaId.FOUNDATION_TUTOR,
        case_id="no_display_ram",
        message="เครื่องเปิดไม่ติดครับอาจารย์",
    )
    reply: AgentReply = runtime.reply(req)

    assert reply.is_safe
    assert not reply.is_blocked
    assert "ลองสังเกตไฟหน้าเคส" in reply.visible_content
    assert reply.model_requested == "gpt-6.1-sol"
    assert reply.tokens_used == 120


def test_agent_runtime_tool_calling_flow():
    # Simulate turn 1: model returns tool call for 'beep_code'
    # turn 2: model uses tool result to produce final reply
    turn = 0

    def handler(**kwargs):
        nonlocal turn
        turn += 1
        if turn == 1:
            return FakeModelResponse(
                content="",
                tool_calls=[{"name": "request_case_evidence", "arguments": {"evidence_id": "beep_code"}}],
            )
        return FakeModelResponse(
            content="จากการฟังเสียงปี๊บ 1 ยาว 2 สั้น แสดงว่าไบออสพบปัญหาเกี่ยวกับหน่วยความจำครับ",
            tokens_used=180,
        )

    runtime = _build_test_runtime(fake_handler=handler)
    req = RuntimeRequest(
        session_id="sess_124",
        student_pseudonym="STU_TEST",
        persona_id=PersonaId.TECHNICIAN,
        case_id="no_display_ram",
        message="ผมขอผลเสียงปี๊บหน่อยครับ",
    )
    reply: AgentReply = runtime.reply(req)

    assert reply.is_safe
    assert len(reply.tool_events) == 1
    assert reply.tool_events[0]["tool_name"] == "request_case_evidence"
    assert "หน่วยความจำ" in reply.visible_content


def test_agent_runtime_handles_timeout_gracefully():
    def timeout_handler(**kwargs):
        raise FakeTimeoutError("Model response timed out after 30s")

    runtime = _build_test_runtime(fake_handler=timeout_handler)
    req = RuntimeRequest(
        session_id="sess_125",
        student_pseudonym="STU_TEST",
        persona_id=PersonaId.FOUNDATION_TUTOR,
        case_id="no_display_ram",
        message="สวัสดีครับ",
    )
    reply = runtime.reply(req)

    assert not reply.is_safe  # Flagged failure
    assert reply.incident_type == "model_timeout"
    assert "ขณะนี้ระบบตอบสนองช้ากว่าปกติ" in reply.visible_content


def test_agent_runtime_handles_rate_limit_gracefully():
    def rate_limit_handler(**kwargs):
        raise FakeRateLimitError("Rate limit reached: 429 Too Many Requests")

    runtime = _build_test_runtime(fake_handler=rate_limit_handler)
    req = RuntimeRequest(
        session_id="sess_126",
        student_pseudonym="STU_TEST",
        persona_id=PersonaId.TECHNICIAN,
        case_id="dhcp_ip",
        message="สวัสดีครับ",
    )
    reply = runtime.reply(req)

    assert not reply.is_safe
    assert reply.incident_type == "rate_limit_exceeded"
    assert "ระบบมีผู้ใช้งานพร้อมกันจำนวนมาก" in reply.visible_content


def test_agent_runtime_blocks_pii_input():
    runtime = _build_test_runtime()
    req = RuntimeRequest(
        session_id="sess_127",
        student_pseudonym="STU_TEST",
        persona_id=PersonaId.TROUBLESHOOTING_COACH,
        case_id="dns_gateway",
        message="ผมชื่อ นายสมชาย รหัส 6614101099 ช่วยดูให้หน่อยครับ",
    )
    reply = runtime.reply(req)

    assert reply.is_blocked
    assert reply.incident_type == "input_pii_detected"
    assert "ข้อมูลส่วนบุคคล" in reply.visible_content
