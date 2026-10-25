"""Audit trail recorder for prompts, cases, and runtime events."""

import json
from typing import Optional, Dict, Any
from sqlalchemy.orm import Session

from app.repository import AuditRepository, IncidentRepository
from app.config_loader import load_prompt_bundle
from app.case_bank import CaseBank
from app.domain import PersonaId


class AuditRecorder:
    """Coordinates recording immutable snapshots and research provenance logs."""

    def __init__(self, db: Session):
        self.db = db
        self.audit_repo = AuditRepository(db)
        self.incident_repo = IncidentRepository(db)

    def snapshot_all_prompts(self, version: str = "v1.0") -> Dict[str, str]:
        """Loads and records immutable snapshots of all prompt bundles."""
        hashes = {}
        for persona_id in PersonaId:
            bundle = load_prompt_bundle(persona_id, version=version)
            payload = json.dumps(
                {
                    "persona_id": bundle.persona_id.value,
                    "prompt_version": bundle.prompt_version,
                    "bundle_hash": bundle.bundle_hash,
                    "persona_policy_hash": bundle.persona_policy_hash,
                    "shared_policy_hash": bundle.shared_policy_hash,
                },
                ensure_ascii=False,
            )
            self.audit_repo.record_config_snapshot(
                config_type="prompt_bundle",
                version=version,
                hash_sha256=bundle.bundle_hash,
                payload=payload,
            )
            hashes[persona_id.value] = bundle.bundle_hash
        return hashes

    def snapshot_all_cases(self, case_bank: CaseBank) -> Dict[str, str]:
        """Records immutable snapshots of all case definitions."""
        hashes = {}
        for case_id, case_def in case_bank.list_cases().items():
            payload = json.dumps(case_def.model_dump(), ensure_ascii=False)
            case_hash = case_bank.get_case_hash(case_id) if hasattr(case_bank, "get_case_hash") else case_def.case_id
            self.audit_repo.record_config_snapshot(
                config_type="case_definition",
                version=case_def.version,
                hash_sha256=case_hash,
                payload=payload,
            )
            hashes[case_id] = case_hash
        return hashes

    def record_tool_call(
        self,
        session_id: str,
        tool_name: str,
        args: Dict[str, Any],
        result: Any,
    ) -> None:
        """Records an internal tool invocation with serialized JSON."""
        self.audit_repo.record_tool_event(
            session_id=session_id,
            tool_name=tool_name,
            tool_args=json.dumps(args, ensure_ascii=False),
            tool_result=json.dumps(result, ensure_ascii=False),
        )

    def record_incident(
        self,
        session_id: str,
        incident_type: str,
        severity: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Records a safety or operational incident."""
        details_str = json.dumps(details, ensure_ascii=False) if details else None
        self.incident_repo.record_incident(
            session_id=session_id,
            incident_type=incident_type,
            severity=severity,
            details=details_str,
        )
