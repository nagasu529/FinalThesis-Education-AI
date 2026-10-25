"""FastAPI application entrypoint for AI Persona Classroom Simulator.

Provides:
- Web views for students (/student) and instructors (/instructor).
- Session lifecycle management (/api/session/start) with deterministic persona routing.
- Guarded chat turn execution (/api/chat) with server-level AI denial for baseline/post/transfer.
- Instructor controls (/api/instructor/*) with emergency activity stopping and teacher override.
- Strict 20-session isolation.
"""

import json
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from app.agent_runtime import AgentReply, AgentRuntime, RuntimeRequest
from app.case_bank import CaseBank
from app.config_loader import load_prompt_bundle
from app.database import get_db, init_db
from app.domain import ModelContract, PersonaId, ReasoningEffort
from app.guardrails import GuardrailChecker
from app.repository import (
    AuditRepository,
    IncidentRepository,
    MessageRepository,
    SessionRepository,
)
from app.router import Assignment, PersonaRouter, RubricScores
from app.settings import settings


class OfflineModelResponse:
    def __init__(
        self,
        content: str = "",
        tool_calls: list[dict[str, Any]] | None = None,
        model_reported: str = "gpt-6.1-sol-offline",
        tokens_used: int = 120,
        response_id: str = "resp_offline_001",
    ):
        self.content = content
        self.tool_calls = tool_calls or []
        self.model_reported = model_reported
        self.tokens_used = tokens_used
        self.response_id = response_id


class OfflineSimulatedClient:
    """Offline intelligent simulator for classroom training when OpenAI key is absent."""

    def generate(
        self,
        messages: list[dict[str, Any]],
        tools: list[Any] | None = None,
        **kwargs: Any,
    ) -> OfflineModelResponse:
        user_text = ""
        for m in reversed(messages):
            if m.get("role") == "user":
                user_text = m.get("content", "")
                break

        text_lower = user_text.lower()

        # Tool calling trigger if student asks for beep sound
        if tools and ("ปี๊บ" in user_text or "beep" in text_lower):
            return OfflineModelResponse(
                content="",
                tool_calls=[
                    {
                        "name": "request_case_evidence",
                        "arguments": {"evidence_id": "beep_code"},
                    }
                ],
            )

        # Check active persona from system prompt
        system_text = messages[0].get("content", "") if messages else ""
        is_tech = ("Observe" in system_text and "Verify" in system_text) or "Technician" in system_text
        is_coach = ("Hypothesis" in system_text and "Decision" in system_text) or "Coach" in system_text

        # 1. Technician Style (Observe -> Check -> Test -> Verify)
        if is_tech:
            if "ไฟติด" in user_text and ("จอ" in user_text or "ภาพ" in user_text):
                reply = (
                    "**[การสังเกต (Observe)]** พบอาการไฟสถานะติด พัดลมหมุน แต่ไม่มีสัญญาณภาพบนจอ\n\n"
                    "⚠️ **[ข้อควรระวังความปลอดภัย]** ปิดสวิตช์และถอดปลั๊กไฟทุกครั้งก่อนเปิดฝาเคส เพื่อป้องกันไฟฟ้าดูดและความเสียหายจากไฟฟ้าสถิต\n\n"
                    "**[ขั้นตอนการตรวจเช็กและทดสอบ (Check & Test)]**\n"
                    "1. ตรวจสอบการเชื่อมต่อสายสัญญาณจอภาพ (VGA/HDMI)\n"
                    "2. ฟังเสียงสัญญาณปี๊บ (Beep code) จากลำโพงเมนบอร์ด\n"
                    "3. ถอดแผงแรม (RAM) ออกมาทำความสะอาดหน้าสัมผัสทองแดงด้วยยางลบดินสอ แล้วเสียบกลับลงล็อกให้แน่น\n\n"
                    "**[การยืนยันผล (Verify)]** เสียบปลั๊กและเปิดเครื่องใหม่อีกครั้งเพื่อสังเกตว่ามีสัญญาณภาพกลับมาหรือไม่ครับ"
                )
            elif "ip" in text_lower or "169.254" in user_text:
                reply = (
                    "**[การสังเกต (Observe)]** อุปกรณ์ได้รับ IP 169.254.x.x (APIPA) ไม่สามารถออกเครือข่ายได้\n\n"
                    "**[ขั้นตอนการตรวจเช็กและทดสอบ (Check & Test)]**\n"
                    "1. ตรวจสอบสถานะไฟ Link LED ที่พอร์ตแลนด้านหลังเครื่อง\n"
                    "2. ทดสอบใช้คำสั่ง ipconfig /release และ ipconfig /renew เพื่อขอรับ IP ใหม่\n"
                    "3. สลับสายแลนหรือพอร์ต Switch เพื่อตัดประเด็นสายชำรุด\n\n"
                    "**[การยืนยันผล (Verify)]** ใช้คำสั่ง ping 127.0.0.1 เพื่อตรวจสอบว่า Network Adapter ทำงานปกติครับ"
                )
            else:
                reply = (
                    f"**[ช่างเทคนิคคอมพิวเตอร์]** รับทราบข้อสังเกต '{user_text[:25]}'\n"
                    "⚠️ คำเตือนความปลอดภัย: ตัดการเชื่อมต่อไฟฟ้าก่อนสัมผัสอุปกรณ์ฮาร์ดแวร์เสมอ\n"
                    "ขอให้ระบุขั้นตอนการตรวจวัดหรืออุปกรณ์ที่คุณต้องการทดสอบเป็นลำดับถัดไปครับ"
                )

        # 2. Troubleshooting Coach Style (Hypothesis -> Evidence -> Question -> Decision)
        elif is_coach:
            if "ไฟติด" in user_text and ("จอ" in user_text or "ภาพ" in user_text):
                reply = (
                    "**[วิเคราะห์สมมติฐาน (Hypothesis)]** อาการเปิดติดแต่ไม่มีภาพ สมมติฐานที่เป็นไปได้มี 3 ประเด็นหลัก:\n"
                    "1. แผง RAM หรือ Slot สกปรก/หลวม ทำให้ไม่ผ่านขั้นตอน POST\n"
                    "2. จอภาพหรือสายสัญญาณชำรุด\n"
                    "3. ภาคจ่ายไฟ (Power Supply) จ่ายไฟ 12V ไม่สมบูรณ์\n\n"
                    "**[ตรวจสอบหลักฐาน (Evidence)]** ในสถานการณ์จำลองนี้ คุณได้รับหลักฐานเรื่องเสียง Beep code จากเมนบอร์ดแล้วหรือยังครับ?\n\n"
                    "**[คำถามกระตุ้นการตัดสินใจ (Question & Decision)]** หากต้องการจำแนกระหว่าง 'ปัญหาที่จอ' กับ 'ปัญหาที่เมนบอร์ด/RAM' นักศึกษาจะเลือกดำเนินการทดสอบใดก่อน เพราะเหตุใดครับ?"
                )
            elif "ip" in text_lower or "169.254" in user_text:
                reply = (
                    "**[วิเคราะห์สมมติฐาน (Hypothesis)]** หมายเลข 169.254 ชี้ว่าระบบ OS กำหนด IP ชั่วคราวเนื่องจากไม่พบการตอบรับจาก DHCP Server\n\n"
                    "**[ตรวจสอบหลักฐาน (Evidence)]** ให้พิจารณาว่าปัญหาอยู่ที่เครื่องเรา (Client), ตัวกลาง (สายแลน/Switch) หรือ Server\n\n"
                    "**[คำถามกระตุ้นการตัดสินใจ (Question & Decision)]** ระหว่าง 'ตั้งค่า Static IP ทดสอบ' กับ 'ตรวจสอบบริการ DHCP' วิธีใดช่วยยืนยันขอบเขตของปัญหาได้ชัดเจนกว่ากันครับ?"
                )
            else:
                reply = (
                    f"**[โค้ชวิเคราะห์สาเหตุ]** จากคำถาม '{user_text[:25]}'\n"
                    "ลองตั้งสมมติฐานชั่วคราวมาก่อน 1 ข้อครับ ว่าอะไรน่าจะเป็นสาเหตุรากเหง้าของปัญหานี้ แล้วเรามาดูหลักฐานสนับสนุนร่วมกันครับ"
                )

        # 3. Foundation Tutor Style (Explain -> Example -> Check)
        else:
            if "ไฟติด" in user_text and ("จอ" in user_text or "ภาพ" in user_text):
                reply = (
                    "**[คำอธิบายหลักการ (Explain)]** เมื่อเรากดปุ่ม Power เมนบอร์ดจะเริ่มกระบวนการ POST (Power-On Self-Test) เพื่อตรวจความพร้อมของ CPU, RAM และอุปกรณ์แสดงผล หากอุปกรณ์ใดบกพร่อง การบูตจะหยุดลงทำให้ไม่มีสัญญาณภาพส่งไปที่จอ\n\n"
                    "**[ตัวอย่างเปรียบเทียบ (Example)]** เปรียบเสมือนร่างกายที่หัวใจเต้นและไฟติด แต่สมองส่วนประมวลผลความจำ (RAM) ไม่ตอบรับ จึงยังไม่สามารถลืมตาตื่นได้\n\n"
                    "⚠️ *ข้อควรระวัง: ถอดปลั๊กไฟทุกครั้งก่อนจับต้องอุปกรณ์ภายใน*\n\n"
                    "**[คำถามตรวจสอบความเข้าใจ (Check)]** จากหลักการข้างต้น นักศึกษาคิดว่าควรเริ่มตรวจเช็กการติดตั้งหน่วยความจำ (RAM) หรือสายสัญญาณจอภาพก่อนดีครับ?"
                )
            elif "ip" in text_lower or "169.254" in user_text:
                reply = (
                    "**[คำอธิบายหลักการ (Explain)]** หมายเลข 169.254 เรียกว่า APIPA เกิดขึ้นเมื่อคอมพิวเตอร์ส่งคำขอ IP ผ่านโปรโตคอล DHCP แต่ไม่ได้รับการตอบรับภายในเวลาที่กำหนด\n\n"
                    "**[ตัวอย่างเปรียบเทียบ (Example)]** เหมือนกับการส่งจดหมายไปที่ทำการไปรษณีย์แต่จดหมายตกหล่นระหว่างทาง เราจึงต้องใช้ที่อยู่ชั่วคราวแก้ขัดไปก่อน\n\n"
                    "**[คำถามตรวจสอบความเข้าใจ (Check)]** นักศึกษาคิดว่าเราควรตรวจสอบการเชื่อมต่อสายแลน หรือบริการ DHCP Server บนเครือข่ายก่อนครับ?"
                )
            else:
                reply = (
                    f"**[ผู้ช่วยสอนมโนทัศน์พื้นฐาน]** ยินดีอธิบายเพิ่มเติมครับ สำหรับประเด็น '{user_text[:25]}'\n"
                    "หัวใจสำคัญของการแก้ปัญหาคือการเข้าใจหน้าที่ของอุปกรณ์ทีละชิ้น ลองอธิบายมโนทัศน์ที่คุณเข้าใจมาได้เลยครับ"
                )

        return OfflineModelResponse(content=reply, tokens_used=180)


# Model client setup (real or offline simulation)
def create_model_client():
    if settings.openai_api_key and settings.openai_api_key.startswith("sk-"):
        try:
            import openai

            class OpenAIClientWrapper:
                def __init__(self, api_key: str):
                    self.client = openai.OpenAI(api_key=api_key)

                def generate(
                    self, messages: list[dict[str, Any]], tools: list[Any] | None = None, **kwargs: Any
                ):
                    formatted_tools = None
                    if tools:
                        formatted_tools = [
                            {"type": "function", "function": t} for t in tools
                        ]

                    res = self.client.chat.completions.create(
                        model=settings.default_model,
                        messages=messages,
                        tools=formatted_tools,
                    )
                    choice = res.choices[0].message
                    t_calls = []
                    if choice.tool_calls:
                        for tc in choice.tool_calls:
                            t_calls.append({
                                "name": tc.function.name,
                                "arguments": json.loads(tc.function.arguments),
                            })
                    return OfflineModelResponse(
                        content=choice.content or "",
                        tool_calls=t_calls,
                        model_reported=res.model,
                        tokens_used=res.usage.total_tokens if res.usage else 150,
                        response_id=res.id,
                    )

            return OpenAIClientWrapper(settings.openai_api_key)
        except Exception:
            return OfflineSimulatedClient()
    return OfflineSimulatedClient()


# Initialize core components
case_bank = CaseBank()
model_contract = ModelContract(
    model_name=settings.default_model,
    reasoning_effort=ReasoningEffort(settings.default_reasoning_effort),
)
prompts = {p: load_prompt_bundle(p, "v1.0") for p in PersonaId}
model_client = create_model_client()
guardrails = GuardrailChecker()

runtime = AgentRuntime(
    case_bank=case_bank,
    model_contract=model_contract,
    prompts=prompts,
    model_client=model_client,
    guardrails=guardrails,
)

# Application paths
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "web" / "static"
TEMPLATES_DIR = BASE_DIR / "web" / "templates"

from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AI Persona Classroom Simulator",
    version="0.1.0",
    description="Isolated classroom simulator with versioned personas and CAR research controls.",
    lifespan=lifespan,
)

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

# Global classroom state & overrides
active_activity: Dict[str, Any] = {
    "case_id": "no_display_ram",
    "activity_mode": "learning",
    "status": "active",
}

teacher_overrides: Dict[str, Dict[str, str]] = {}


# ---------------------------------------------------------------------------
# HTML Web Routes
# ---------------------------------------------------------------------------

@app.get("/", response_class=RedirectResponse)
def root_redirect():
    return RedirectResponse(url="/student")


@app.get("/student", response_class=HTMLResponse)
def student_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="student.html",
        context={
            "session_id": "",
            "ai_allowed": True,
            "persona_title": "รอการจัดสรรบทบาท",
            "persona_desc": "กรุณาเริ่มต้นเซสชันเพื่อรับโจทย์จำลอง",
            "student_pseudonym": "STD_GUEST",
            "case_title": active_activity.get("case_id", "no_display_ram"),
        },
    )


@app.get("/instructor", response_class=HTMLResponse)
def instructor_page(request: Request):
    with get_db() as db:
        session_repo = SessionRepository(db)
        sessions = session_repo.list_all_sessions()
        return templates.TemplateResponse(
            request=request,
            name="instructor.html",
            context={
                "sessions": sessions,
                "active_activity": active_activity,
            },
        )


# ---------------------------------------------------------------------------
# Student API Endpoints
# ---------------------------------------------------------------------------

class StartSessionRequest(BaseModel):
    student_pseudonym: str
    case_id: str
    activity_mode: str = "learning"
    rubric_scores: Optional[Dict[str, int]] = None
    target_persona: Optional[str] = None


class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.post("/api/session/start")
def start_session(req: StartSessionRequest):
    pseudonym = req.student_pseudonym.strip()
    activity_mode = req.activity_mode.strip().lower()

    # Determine rubric scores
    scores_dict = req.rubric_scores or {
        "problem_identification": 1,
        "hypothesis_generation": 1,
        "diagnostic_planning": 1,
        "evidence_interpretation": 1,
        "decision_making": 1,
        "verification": 1,
    }
    # Ensure all 6 dimensions exist
    full_scores = {
        "problem_identification": scores_dict.get("problem_identification", 1),
        "hypothesis_generation": scores_dict.get("hypothesis_generation", 1),
        "diagnostic_planning": scores_dict.get("diagnostic_planning", 1),
        "evidence_interpretation": scores_dict.get("evidence_interpretation", 1),
        "decision_making": scores_dict.get("decision_making", 1),
        "verification": scores_dict.get("verification", 1),
    }
    rubric = RubricScores(**full_scores)

    # Check for direct persona choice or teacher override
    target = req.target_persona.strip() if req.target_persona else ""
    valid_personas = [p.value for p in PersonaId]

    if target and target in valid_personas:
        assignment = Assignment(
            student_pseudonym=pseudonym,
            rubric_scores=rubric,
            teacher_override=PersonaId(target),
            override_reason=f"Explicit selection for testing: {target}",
        )
    elif pseudonym in teacher_overrides:
        override_info = teacher_overrides[pseudonym]
        assignment = Assignment(
            student_pseudonym=pseudonym,
            rubric_scores=rubric,
            teacher_override=PersonaId(override_info["assigned_persona"]),
            override_reason=override_info["reason"],
        )
    else:
        assignment = Assignment(
            student_pseudonym=pseudonym,
            rubric_scores=rubric,
        )

    resolved_persona = PersonaRouter.resolve(assignment)

    # Server-level AI denial rule: strictly prohibited during baseline, post, and transfer
    ai_allowed = activity_mode not in ["baseline", "post", "transfer"]

    session_id = f"sess_{uuid.uuid4().hex[:12]}"

    with get_db() as db:
        session_repo = SessionRepository(db)
        session_repo.create_session(
            session_id=session_id,
            student_pseudonym=pseudonym,
            case_id=req.case_id,
            assigned_persona=resolved_persona.value,
            activity_mode=activity_mode,
        )

    return {
        "session_id": session_id,
        "student_pseudonym": pseudonym,
        "case_id": req.case_id,
        "activity_mode": activity_mode,
        "assigned_persona": resolved_persona.value,
        "ai_allowed": ai_allowed,
    }


@app.post("/api/chat")
def chat_turn(req: ChatRequest):
    with get_db() as db:
        session_repo = SessionRepository(db)
        session = session_repo.get_session(req.session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")

        if not session.is_active:
            raise HTTPException(status_code=400, detail="Session is closed or inactive")

        # Invariant: Server-level AI interaction denial
        if session.activity_mode.lower() in ["baseline", "post", "transfer"]:
            raise HTTPException(
                status_code=403,
                detail="AI interaction is strictly prohibited during baseline, post-test, and transfer assessment activities.",
            )

        msg_repo = MessageRepository(db)
        history_records = msg_repo.get_messages_for_session(session.id)
        history = [
            {"role": m.role, "content": m.visible_content} for m in history_records
        ]

        persona_enum = PersonaId(session.assigned_persona)
        runtime_req = RuntimeRequest(
            session_id=session.id,
            student_pseudonym=session.student_pseudonym,
            persona_id=persona_enum,
            case_id=session.case_id,
            message=req.message,
            history=history,
        )

        reply: AgentReply = runtime.reply(runtime_req)

        # Persist student message
        msg_repo.add_message(
            session_id=session.id,
            role="user",
            visible_content=req.message,
            raw_content=req.message,
        )

        # Persist assistant message
        msg_repo.add_message(
            session_id=session.id,
            role="assistant",
            visible_content=reply.visible_content,
            raw_content=reply.content,
            prompt_version="v1.0",
            case_version="v1.0",
            model_requested=reply.model_requested,
            model_reported=reply.model_reported,
            reasoning_effort=reply.reasoning_effort,
            response_id=reply.response_id,
            token_completion=reply.tokens_used,
            safety_flags=",".join(reply.safety_flags) if reply.safety_flags else None,
            visibility_status="blocked" if reply.is_blocked else "visible",
        )

        # Persist incidents if triggered
        if reply.incident_type:
            incident_repo = IncidentRepository(db)
            incident_repo.record_incident(
                session_id=session.id,
                incident_type=reply.incident_type,
                severity="warning" if not reply.is_blocked else "high",
                details=",".join(reply.safety_flags),
            )

        # Persist tool events if any
        if reply.tool_events:
            audit_repo = AuditRepository(db)
            for te in reply.tool_events:
                audit_repo.record_tool_event(
                    session_id=session.id,
                    tool_name=te.get("tool_name", "unknown"),
                    tool_args=json.dumps(te.get("arguments", {}), ensure_ascii=False),
                    tool_result=json.dumps(te.get("result", {}), ensure_ascii=False),
                )

        return {
            "visible_reply": reply.visible_content,
            "is_safe": reply.is_safe,
            "is_blocked": reply.is_blocked,
            "persona_id": session.assigned_persona,
        }


# ---------------------------------------------------------------------------
# Instructor Control Surface Endpoints
# ---------------------------------------------------------------------------

def verify_instructor_key(
    x_instructor_key: Optional[str] = Header(None, alias="X-Instructor-Key"),
):
    if not x_instructor_key or x_instructor_key != settings.session_secret_key:
        raise HTTPException(
            status_code=401, detail="Unauthorized: Invalid instructor key"
        )
    return x_instructor_key


class ActivityOpenRequest(BaseModel):
    case_id: str
    activity_mode: str = "learning"


class OverrideRequest(BaseModel):
    student_pseudonym: str
    assigned_persona: str
    reason: str


@app.post("/api/instructor/activity/open")
def open_classroom_activity(
    req: ActivityOpenRequest,
    key: str = Depends(verify_instructor_key),
):
    active_activity["case_id"] = req.case_id
    active_activity["activity_mode"] = req.activity_mode
    active_activity["status"] = "active"
    return {
        "status": "active",
        "case_id": req.case_id,
        "activity_mode": req.activity_mode,
    }


@app.post("/api/instructor/activity/stop")
def stop_all_classroom_activities(
    key: str = Depends(verify_instructor_key),
):
    with get_db() as db:
        session_repo = SessionRepository(db)
        active_sessions = session_repo.list_active_sessions()
        for s in active_sessions:
            session_repo.close_session(s.id)
        active_activity["status"] = "stopped"
        return {
            "status": "stopped",
            "stopped_count": len(active_sessions),
        }


@app.get("/api/instructor/sessions")
def list_student_sessions(
    key: str = Depends(verify_instructor_key),
):
    with get_db() as db:
        session_repo = SessionRepository(db)
        sessions = session_repo.list_all_sessions()
        return [
            {
                "session_id": s.id,
                "student_pseudonym": s.student_pseudonym,
                "case_id": s.case_id,
                "assigned_persona": s.assigned_persona,
                "activity_mode": s.activity_mode,
                "is_active": s.is_active,
                "created_at": s.created_at.isoformat() if s.created_at else None,
            }
            for s in sessions
        ]


@app.post("/api/instructor/override")
def record_teacher_override(
    req: OverrideRequest,
    key: str = Depends(verify_instructor_key),
):
    valid_personas = [p.value for p in PersonaId]
    if req.assigned_persona not in valid_personas:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid persona '{req.assigned_persona}'. Valid options: {valid_personas}",
        )

    if not req.reason or not req.reason.strip():
        raise HTTPException(
            status_code=400,
            detail="Pedagogical reason is required for teacher override",
        )

    teacher_overrides[req.student_pseudonym] = {
        "assigned_persona": req.assigned_persona,
        "reason": req.reason,
    }

    return {
        "student_pseudonym": req.student_pseudonym,
        "assigned_persona": req.assigned_persona,
        "reason": req.reason,
        "status": "recorded",
    }
