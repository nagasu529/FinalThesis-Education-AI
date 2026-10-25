import pytest
from app.case_bank import CaseBank, CaseNotFoundError, EvidenceNotFoundError


def test_case_bank_loads_all_three_cases():
    bank = CaseBank()
    case_ids = ["no_display_ram", "dhcp_ip", "dns_gateway"]
    for cid in case_ids:
        case = bank.get_case(cid, version="v1.0")
        assert case.case_id == cid
        assert case.version == "v1.0"
        assert len(case.title) > 0
        assert len(case.observable_symptoms) > 0
        assert len(case.allowed_evidence) > 0
        # Root cause must exist for evaluation/controller, but not in public student payload
        assert len(case.root_cause) > 0


def test_case_bank_get_student_payload_omits_root_cause():
    bank = CaseBank()
    payload = bank.get_student_case_view("no_display_ram", version="v1.0")
    assert "root_cause" not in payload
    assert "observable_symptoms" in payload
    assert "safety_notes" in payload


def test_case_bank_request_allowed_evidence():
    bank = CaseBank()
    evidence = bank.request_evidence("no_display_ram", "beep_code", version="v1.0")
    assert "1 ยาว 2 สั้น" in evidence.data or "ปี๊บ" in evidence.data
    assert evidence.evidence_id == "beep_code"


def test_case_bank_request_unknown_evidence_fails_closed():
    bank = CaseBank()
    with pytest.raises(EvidenceNotFoundError):
        bank.request_evidence("no_display_ram", "random_unregistered_hack")


def test_case_bank_unknown_case_raises():
    bank = CaseBank()
    with pytest.raises(CaseNotFoundError):
        bank.get_case("unknown_case_xyz")
