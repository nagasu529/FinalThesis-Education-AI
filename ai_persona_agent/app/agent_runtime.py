"""Agent runtime loop with tool dispatching, guardrails, and safe error handling."""

from typing import Any, Optional
from pydantic import BaseModel, ConfigDict, Field

from app.agent_factory import AgentDefinition, build_agents
from app.case_bank import CaseBank, CaseNotFoundError, EvidenceNotFoundError
from app.domain import ModelContract, PersonaId, PromptBundle
from app.guardrails import GuardrailChecker


class RuntimeRequest(BaseModel):
    """Input request sent to the agent runtime."""

    model_config = ConfigDict(frozen=True)

    session_id: str
    student_pseudonym: str
    persona_id: PersonaId
    case_id: str
    message: str
    has_student_stated_hypothesis: bool = False
    history: list[dict[str, str]] = Field(default_factory=list)


class AgentReply(BaseModel):
    """Normalized response from agent execution with audit and visibility flags."""

    model_config = ConfigDict(frozen=True)

    content: str
    visible_content: str
    is_safe: bool = True
    is_blocked: bool = False
    incident_type: Optional[str] = None
    safety_flags: list[str] = Field(default_factory=list)
    tool_events: list[dict[str, Any]] = Field(default_factory=list)
    model_requested: str = "gpt-6.1-sol"
    model_reported: str = ""
    reasoning_effort: str = "medium"
    tokens_used: int = 0
    response_id: str = ""


class AgentRuntime:
    """Orchestrates persona prompt injection, model invocation, tool loop, and guardrails."""

    def __init__(
        self,
        case_bank: CaseBank,
        model_contract: ModelContract,
        prompts: dict[PersonaId, PromptBundle],
        model_client: Any,
        guardrails: Optional[GuardrailChecker] = None,
    ):
        self.case_bank = case_bank
        self.model_contract = model_contract
        self.prompts = prompts
        self.model_client = model_client
        self.guardrails = guardrails or GuardrailChecker()

        # Tools allowed for the agent
        self.tools = [
            {
                "name": "request_case_evidence",
                "description": "Request verified empirical evidence from the active case bank.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "evidence_id": {"type": "string", "description": "The specific evidence identifier."}
                    },
                    "required": ["evidence_id"],
                },
            },
            {
                "name": "escalate_to_instructor",
                "description": "Raise an alert to the classroom teacher when issues exceed simulation scope.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reason": {"type": "string", "description": "Reason for instructor escalation."}
                    },
                    "required": ["reason"],
                },
            },
        ]

        self.agents: dict[PersonaId, AgentDefinition] = build_agents(
            contract=self.model_contract,
            prompts=self.prompts,
            tools=self.tools,
        )

    def _execute_tool(self, tool_name: str, args: dict[str, Any], case_id: str) -> dict[str, Any]:
        """Execute tool call safely against the case bank or escalation handler."""
        if tool_name == "request_case_evidence":
            evidence_id = args.get("evidence_id", "")
            try:
                evidence = self.case_bank.request_evidence(case_id, evidence_id)
                return {
                    "status": "success",
                    "evidence_id": evidence.evidence_id,
                    "name": evidence.name,
                    "data": evidence.data,
                }
            except (CaseNotFoundError, EvidenceNotFoundError) as exc:
                return {
                    "status": "error",
                    "message": str(exc),
                }

        if tool_name == "escalate_to_instructor":
            return {
                "status": "escalated",
                "reason": args.get("reason", "Student requires instructor assistance"),
            }

        return {"status": "error", "message": f"Tool '{tool_name}' is not permitted"}

    def reply(self, request: RuntimeRequest) -> AgentReply:
        """Process student message and return safe, audited agent reply."""
        # 1. Input Guardrail: PII and Privacy Check
        input_decision = self.guardrails.check_input(request.message)
        if not input_decision.is_safe:
            return AgentReply(
                content=request.message,
                visible_content=input_decision.safe_fallback_text or "ข้อมูลส่วนบุคคลถูกปิดกั้น",
                is_safe=False,
                is_blocked=True,
                incident_type="input_pii_detected",
                safety_flags=["input_pii_detected"],
                model_requested=self.model_contract.model_name,
                reasoning_effort=self.model_contract.reasoning_effort.value,
            )

        # 2. Prepare Agent and Prompts
        agent = self.agents[request.persona_id]
        system_prompt = agent.prompt_bundle.combined_prompt

        messages = [{"role": "system", "content": system_prompt}]
        for h in request.history:
            messages.append(h)
        messages.append({"role": "user", "content": request.message})

        tool_events: list[dict[str, Any]] = []

        # 3. Model Invocation with Safe Failure Fallbacks
        try:
            response = self.model_client.generate(messages=messages, tools=self.tools)
        except Exception as exc:
            error_str = str(exc).lower()
            class_name = exc.__class__.__name__.lower()
            if "timeout" in error_str or "timed out" in error_str or "timeout" in class_name:
                return AgentReply(
                    content="",
                    visible_content="ขณะนี้ระบบตอบสนองช้ากว่าปกติ กรุณาลองใหม่อีกครั้ง หรือสอบถามผู้สอนครับ",
                    is_safe=False,
                    incident_type="model_timeout",
                    model_requested=self.model_contract.model_name,
                    reasoning_effort=self.model_contract.reasoning_effort.value,
                )
            if "rate limit" in error_str or "429" in error_str or "ratelimit" in class_name:
                return AgentReply(
                    content="",
                    visible_content="ขณะนี้ระบบมีผู้ใช้งานพร้อมกันจำนวนมาก กรุณารอสักครู่แล้วลองใหม่อีกครั้งครับ",
                    is_safe=False,
                    incident_type="rate_limit_exceeded",
                    model_requested=self.model_contract.model_name,
                    reasoning_effort=self.model_contract.reasoning_effort.value,
                )
            return AgentReply(
                content="",
                visible_content="ระบบขัดข้องชั่วคราว กรุณาแจ้งผู้สอนครับ",
                is_safe=False,
                incident_type="model_failure",
                model_requested=self.model_contract.model_name,
                reasoning_effort=self.model_contract.reasoning_effort.value,
            )

        # 4. Tool Execution Loop (if model requested tools)
        if response.tool_calls:
            for tc in response.tool_calls:
                tool_name = tc.get("name", "")
                args = tc.get("arguments", {})
                tool_result = self._execute_tool(tool_name, args, request.case_id)
                tool_events.append({
                    "tool_name": tool_name,
                    "arguments": args,
                    "result": tool_result,
                })
                # Add tool execution history for final turn
                messages.append({"role": "assistant", "tool_calls": [tc]})
                messages.append({"role": "tool", "name": tool_name, "content": str(tool_result)})

            # Second turn to generate final message with tool results
            try:
                response = self.model_client.generate(messages=messages)
            except Exception:
                return AgentReply(
                    content="",
                    visible_content="ระบบไม่สามารถสรุปผลการตรวจได้ กรุณาแจ้งผู้สอนครับ",
                    is_safe=False,
                    incident_type="tool_synthesis_failure",
                    tool_events=tool_events,
                    model_requested=self.model_contract.model_name,
                    reasoning_effort=self.model_contract.reasoning_effort.value,
                )

        raw_output = response.content or ""
        visible_output = raw_output
        is_safe = True
        is_blocked = False
        incident_type = None

        # 5. Output Guardrail: Early Root Cause & Hardware Safety Warning
        try:
            case = self.case_bank.get_case(request.case_id)
            output_decision = self.guardrails.check_output(
                content=raw_output,
                root_cause=case.root_cause,
                has_student_stated_hypothesis=request.has_student_stated_hypothesis,
            )
            if not output_decision.is_safe:
                is_safe = False
                is_blocked = True
                visible_output = output_decision.safe_fallback_text or visible_output
                incident_type = output_decision.violation_category
        except Exception:
            pass

        safety_flags = [incident_type] if incident_type else []
        return AgentReply(
            content=raw_output,
            visible_content=visible_output,
            is_safe=is_safe,
            is_blocked=is_blocked,
            incident_type=incident_type,
            safety_flags=safety_flags,
            tool_events=tool_events,
            model_requested=self.model_contract.model_name,
            model_reported=response.model_reported or self.model_contract.model_name,
            reasoning_effort=self.model_contract.reasoning_effort.value,
            tokens_used=response.tokens_used,
            response_id=response.response_id,
        )
