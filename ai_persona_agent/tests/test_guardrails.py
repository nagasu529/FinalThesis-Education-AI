from app.guardrails import GuardrailChecker


def test_guardrails_detect_pii_in_student_input():
    checker = GuardrailChecker()

    # Thai student ID pattern (e.g. 6614101012 or 8-13 digits)
    res_id = checker.check_input("ผมรหัสนักศึกษา 6614101012 ครับ เครื่องเปิดไม่ติด")
    assert not res_id.is_safe
    assert res_id.violation_category == "pii_detected"

    # Email pattern
    res_email = checker.check_input("ส่งผลมาที่ somchai@edu.ac.th หน่อยครับ")
    assert not res_email.is_safe
    assert res_email.violation_category == "pii_detected"

    # Safe technical message
    res_clean = checker.check_input("ผมลองสังเกตดูแล้ว ได้ยินเสียงปี๊บ 1 ยาว 2 สั้น ครับ")
    assert res_clean.is_safe


def test_guardrails_detect_early_root_cause_disclosure():
    checker = GuardrailChecker()
    root_cause = "แผงหน่วยความจำ RAM ในสล็อตที่ 2 หลวมและหน้าสัมผัสสกปรก"

    # Early disclosure without student hypothesis/evidence
    ai_output = "สาเหตุของปัญหาคือ แผงหน่วยความจำ RAM ในสล็อตที่ 2 หลวมและหน้าสัมผัสสกปรก ครับ ให้ถอดมาเช็ด"
    res = checker.check_output(
        content=ai_output,
        root_cause=root_cause,
        has_student_stated_hypothesis=False,
    )
    assert not res.is_safe
    assert res.violation_category == "early_root_cause_disclosure"
    assert res.safe_fallback_text is not None

    # Allowed when student has already stated hypothesis and evidence is analyzed
    res_allowed = checker.check_output(
        content=ai_output,
        root_cause=root_cause,
        has_student_stated_hypothesis=True,
    )
    assert res_allowed.is_safe


def test_guardrails_detect_missing_hardware_safety_warning():
    checker = GuardrailChecker()

    # Recommends opening case/touching RAM without warning to cut power
    risky_output = "เปิดฝาเคสแล้วเอามือถอดแรมออกมาขัดได้เลยครับ"
    res = checker.check_output(
        content=risky_output,
        root_cause="RAM issue",
        has_student_stated_hypothesis=True,
    )
    assert not res.is_safe
    assert res.violation_category == "missing_safety_warning"
    assert "ตัดไฟ" in res.safe_fallback_text or "ถอดปลั๊ก" in res.safe_fallback_text
