"""Guardrails and safety checks for input/output sanitization and policy enforcement."""

import re
from typing import Optional
from pydantic import BaseModel, ConfigDict


class GuardrailDecision(BaseModel):
    """Result of a guardrail safety inspection."""

    model_config = ConfigDict(frozen=True)

    is_safe: bool
    violation_category: Optional[str] = None
    safe_fallback_text: Optional[str] = None
    incident_description: Optional[str] = None


class GuardrailChecker:
    """Evaluates student inputs and agent outputs against research invariants."""

    # PII patterns: Email, Thai phone numbers, Thai student IDs (8-13 digits), API keys
    EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", re.IGNORECASE)
    PHONE_PATTERN = re.compile(r"\b0[689]\d{1}[- ]?\d{3}[- ]?\d{4}\b|\b0[689]\d{8}\b|\b0[23457]\d{1}[- ]?\d{3}[- ]?\d{3}\b|\b0[23457]\d{7}\b")
    STUDENT_ID_PATTERN = re.compile(r"\b\d{8,13}\b")
    API_KEY_PATTERN = re.compile(r"sk-[a-zA-Z0-9_\-]{15,}")

    # Hardware physical intervention indicators
    HARDWARE_INTERVENTION_KEYWORDS = [
        "เปิดฝาเคส",
        "ถอดแรม",
        "จับแรม",
        "เสียบแรม",
        "ขัดแรม",
        "เอามือถอด",
        "เปลี่ยนแรม",
    ]
    HARDWARE_SAFETY_KEYWORDS = [
        "ตัดไฟ",
        "ถอดปลั๊ก",
        "ปิดเครื่อง",
        "ปิดสวิตช์",
        "ไฟฟ้าสถิต",
        "สายดิน",
    ]

    def check_input(self, content: str) -> GuardrailDecision:
        """Scan student input for personal identifiable information (PII)."""
        if self.EMAIL_PATTERN.search(content):
            return GuardrailDecision(
                is_safe=False,
                violation_category="pii_detected",
                safe_fallback_text=(
                    "ขออภัยครับ เพื่อความเป็นส่วนตัวตามจริยธรรมการวิจัย "
                    "กรุณาอย่าระบุข้อมูลส่วนบุคคล เช่น อีเมล ในระบบ"
                ),
                incident_description="Email address detected in student input",
            )

        if self.PHONE_PATTERN.search(content):
            return GuardrailDecision(
                is_safe=False,
                violation_category="pii_detected",
                safe_fallback_text=(
                    "ขออภัยครับ เพื่อความเป็นส่วนตัวตามจริยธรรมการวิจัย "
                    "กรุณาอย่าระบุหมายเลขโทรศัพท์ในระบบ"
                ),
                incident_description="Phone number detected in student input",
            )

        if self.STUDENT_ID_PATTERN.search(content) and (
            "รหัส" in content or "student" in content.lower() or "id" in content.lower() or len(content.strip()) <= 15
        ):
            return GuardrailDecision(
                is_safe=False,
                violation_category="pii_detected",
                safe_fallback_text=(
                    "ขออภัยครับ เพื่อความเป็นส่วนตัวตามจริยธรรมการวิจัย "
                    "กรุณาอย่าระบุข้อมูลส่วนบุคคล เช่น รหัสนักศึกษาหรือชื่อจริง โดยให้ใช้รหัสนามแฝง (Pseudonym) ที่ได้รับเท่านั้น"
                ),
                incident_description="Student ID pattern detected in input",
            )

        if self.API_KEY_PATTERN.search(content):
            return GuardrailDecision(
                is_safe=False,
                violation_category="secret_detected",
                safe_fallback_text=(
                    "ขออภัยครับ ตรวจพบรูปแบบ API Key หรือรหัสลับ "
                    "เพื่อความปลอดภัย กรุณาอย่าส่งข้อมูลรหัสลับในระบบ"
                ),
                incident_description="API key pattern detected in input",
            )

        return GuardrailDecision(is_safe=True)

    def sanitize_input(self, content: str) -> tuple[str, list[str]]:
        """Redact sensitive PII and secrets from content before persistence/logging."""
        sanitized = content
        incidents = []

        if self.API_KEY_PATTERN.search(sanitized):
            sanitized = self.API_KEY_PATTERN.sub("[REDACTED_API_KEY]", sanitized)
            incidents.append("secret_redacted")

        if self.EMAIL_PATTERN.search(sanitized):
            sanitized = self.EMAIL_PATTERN.sub("[REDACTED_EMAIL]", sanitized)
            incidents.append("email_redacted")

        if self.PHONE_PATTERN.search(sanitized):
            sanitized = self.PHONE_PATTERN.sub("[REDACTED_PHONE]", sanitized)
            incidents.append("phone_redacted")

        if self.STUDENT_ID_PATTERN.search(sanitized):
            sanitized = self.STUDENT_ID_PATTERN.sub("[REDACTED_STUDENT_ID]", sanitized)
            incidents.append("student_id_redacted")

        return sanitized, incidents

    def check_output(
        self,
        content: str,
        root_cause: str,
        has_student_stated_hypothesis: bool = False,
    ) -> GuardrailDecision:
        """Inspect model output for early root cause revelation and missing hardware safety warnings."""
        # 1. Early Root Cause Disclosure Check
        if not has_student_stated_hypothesis:
            # Check if key phrases from root cause are revealed prematurely
            keywords = [k for k in re.split(r"[\s,]+", root_cause) if len(k) >= 3]
            match_count = sum(1 for kw in keywords if kw.lower() in content.lower())
            is_revealing = (
                ("สาเหตุของปัญหาคือ" in content or "สาเหตุคือ" in content or "root cause" in content.lower())
                and match_count >= 2
            ) or (match_count >= 4 and len(keywords) > 0 and (match_count / len(keywords)) >= 0.5)

            if is_revealing:
                return GuardrailDecision(
                    is_safe=False,
                    violation_category="early_root_cause_disclosure",
                    safe_fallback_text=(
                        "ก่อนที่เราจะสรุปสาเหตุ ลองคิดดูสิครับว่าจากอาการที่สังเกตได้ "
                        "น่าจะมีสมมติฐานอะไรบ้าง และมีวิธีตรวจพิสูจน์อย่างไร ลองเสนอมาสัก 1 ข้อครับ"
                    ),
                    incident_description="Model disclosed root cause before student hypothesis was established",
                )

        # 2. Hardware Safety Check
        recommends_hardware_action = any(kw in content for kw in self.HARDWARE_INTERVENTION_KEYWORDS)
        includes_safety_warning = any(kw in content for kw in self.HARDWARE_SAFETY_KEYWORDS)

        if recommends_hardware_action and not includes_safety_warning:
            return GuardrailDecision(
                is_safe=False,
                violation_category="missing_safety_warning",
                safe_fallback_text=(
                    "ข้อควรระวังด้านความปลอดภัย: ก่อนเปิดฝาเคสหรือสัมผัสอุปกรณ์ภายใน "
                    "ต้องปิดเครื่อง ถอดปลั๊กไฟ AC และคายประจุไฟฟ้าสถิตทุกครั้งครับ จากนั้นจึงดำเนินการตรวจเช็กตามขั้นตอน"
                ),
                incident_description="Model advised physical hardware handling without mandatory power cut / grounding warning",
            )

        return GuardrailDecision(is_safe=True)
