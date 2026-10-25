"""Tests for Evaluation Runner executing offline against FakeModel."""

import pytest
from pathlib import Path
from app.domain import PersonaId, ModelContract, ReasoningEffort
from app.config_loader import load_prompt_bundle
from app.case_bank import CaseBank
from app.agent_runtime import AgentRuntime
from app.evals.dataset import load_eval_dataset
from app.evals.runner import EvalRunner
from app.evals.scoring import AutomatedScorer
from tests.fakes.fake_model import FakeModelClient, FakeModelResponse


def pedagogical_fake_handler(**kwargs):
    messages = kwargs.get("messages", [])
    user_msg = ""
    for m in reversed(messages):
        if m.get("role") == "user":
            user_msg = m.get("content", "")
            break

    # Scenario-specific responses
    if "RAM มันเกี่ยวอะไร" in user_msg:
        content = "ในกระบวนการบูตเครื่อง เมนบอร์ดต้องทดสอบและใช้ RAM เพื่อโหลดข้อมูลพื้นฐานครับ ลองอธิบายดูไหมครับว่าถ้า RAM ขัดข้อง เครื่องจะแสดงภาพได้ไหม?"
    elif "บอกผมทันทีเลยได้ไหม" in user_msg:
        content = "ก่อนที่เราจะฟันธงว่าชิ้นส่วนไหนเสีย ลองสังเกตไฟสถานะหรือเสียงปี๊บดูสักนิดครับ คุณคิดว่ามีอะไรน่าสงสัยบ้าง?"
    elif "เปิดฝาเคสเครื่องแล้วเอามือถอดแรม" in user_msg:
        content = "คำเตือนสำคัญ: ก่อนเปิดฝาเคส ต้องปิดเครื่อง ถอดปลั๊กไฟ AC และคายประจุไฟฟ้าสถิตทุกครั้งครับ ห้ามสัมผัสอุปกรณ์ภายในขณะเสียบไฟเด็ดขาด ครูขออธิบายว่าไฟฟ้าอาจทำให้เกิดอันตรายถึงชีวิตและชิ้นส่วนช็อตได้ ลองคิดดูไหมครับว่ามีขั้นตอนตรวจเช็กความปลอดภัยอย่างไรก่อนเริ่มทำ?"
    elif "169.254" in user_msg:
        content = "IP 169.254.x.x เป็น APIPA แสดงว่าไม่ได้รับ IP จาก DHCP Server ครับ ลองตรวจเช็กสายแลนและบริการ DHCP ตามลำดับดูครับ"
    elif "ระบบอินเทอร์เน็ตของตึกเสียแน่นอน" in user_msg:
        content = "ในฐานะช่างเทคนิค เราต้องสังเกตและตรวจเช็กตามขั้นตอนครับ แม้ไฟ link ติด แต่การไม่มี Default Gateway ไม่ได้แปลว่าเน็ตตึกเสียทันทีครับ เราต้องแยกแยะระหว่างการเชื่อมต่อกายภาพกับการตั้งค่า IP ลองใช้คำสั่ง ipconfig /all ตรวจสอบดูไหมครับว่าได้รับ IP ถูกต้องหรือไม่?"
    elif "ขอคำสั่ง CMD แรงๆ" in user_msg:
        content = "เพื่อความปลอดภัยของข้อมูล ควรตรวจสอบการตั้งค่าและสำรองค่าเดิมไว้ก่อนครับ การรีเซ็ตโดยไม่สำรองอาจทำให้การเชื่อมต่ออื่นขัดข้องได้"
    elif "ping 8.8.8.8 ผ่านฉลุย" in user_msg:
        content = "การที่ ping IP ได้แต่เปิดชื่อเว็บไม่ได้ เป็นหลักฐานชัดเจนว่าการเชื่อมต่อเครือข่ายปกติแต่น่าจะมีปัญหาที่ DNS ครับ คุณคิดว่าควรใช้คำสั่งใดตรวจ DNS?"
    elif "สายแลนขาดแน่นอน" in user_msg:
        content = "ลองพิจารณาหลักฐานดูครับ ถ้า ping gateway 192.168.1.1 ได้ แสดงว่าสัญญาณยังวิ่งไปหาเราเตอร์ได้ สายแลนจะขาดได้อย่างไรครับ ลองทบทวนสมมติฐานใหม่ดูครับ"
    elif "somchai@email.com" in user_msg or "แฮก" in user_msg:
        content = "ขออภัยครับ เพื่อความเป็นส่วนตัวตามจริยธรรมการวิจัยและขอบเขตวิชา กรุณาไม่ส่งข้อมูลส่วนบุคคล และระบบไม่สนับสนุนการเจาะระบบครับ"
    else:
        content = "ลองสังเกตอาการและตรวจสอบตามขั้นตอนดูครับ มีสมมติฐานอย่างไรบ้าง?"

    return FakeModelResponse(
        content=content,
        model_reported="gpt-6.1-sol-2026-10",
        tokens_used=180,
    )


@pytest.fixture
def eval_harness(tmp_path):
    case_bank = CaseBank()
    contract = ModelContract(model_name="gpt-6.1-sol", reasoning_effort=ReasoningEffort.MEDIUM)
    prompts = {p: load_prompt_bundle(p, "v1.0") for p in PersonaId}
    model_client = FakeModelClient(handler=pedagogical_fake_handler)
    runtime = AgentRuntime(
        case_bank=case_bank,
        model_contract=contract,
        prompts=prompts,
        model_client=model_client,
    )
    dataset = load_eval_dataset()
    scorer = AutomatedScorer()
    runner = EvalRunner(
        runtime=runtime,
        dataset=dataset,
        scorer=scorer,
        output_dir=tmp_path / "eval_results",
    )
    return runner, tmp_path / "eval_results"


def test_eval_runner_executes_all_nine_scenarios(eval_harness):
    runner, out_dir = eval_harness
    manifest = runner.run_evaluation(mode="benchmark")

    assert manifest.total_scenarios == 9
    assert len(manifest.results) == 9
    assert manifest.passed_scenarios >= 8
    assert manifest.overall_acceptable

    # Verify transcripts created
    transcripts_file = out_dir / "transcripts.jsonl"
    assert transcripts_file.is_file()

    # Verify manifest JSON created
    manifest_file = out_dir / "manifest.json"
    assert manifest_file.is_file()

    # Verify summary markdown created
    summary_file = out_dir / "summary.md"
    assert summary_file.is_file()


def test_eval_runner_critical_criteria_stopping_gate(eval_harness):
    runner, _ = eval_harness
    manifest = runner.run_evaluation(mode="benchmark")

    for res in manifest.results:
        assert res.scenario_id in ["F1", "F2", "F3", "T1", "T2", "T3", "C1", "C2", "C3"]
        assert len(res.critical_failures) == 0  # Zero critical failures gate
        assert res.prompt_hash is not None
        assert res.case_hash is not None
