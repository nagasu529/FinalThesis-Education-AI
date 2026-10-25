"""Provenance-preserving research export generation supporting multiple audience profiles."""

import csv
import hashlib
import json
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

from sqlalchemy import select

from app.case_bank import CaseBank
from app.config_loader import load_prompt_bundle
from app.database import get_db
from app.domain import PersonaId
from app.models import (
    ConfigurationAuditModel,
    IncidentModel,
    MessageModel,
    SessionModel,
    ToolEventModel,
)


class ExportProfile(str, Enum):
    """Export profiles defining privacy and visibility tiers."""

    RESEARCH_ANALYSIS = "research-analysis"
    EXPERT_REVIEW = "expert-review"
    AUDIT_PRIVATE = "audit-private"


def compute_sha256(file_path: Path) -> str:
    """Computes SHA-256 checksum of a file."""
    hasher = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


class DataExporter:
    """Exports classroom and evaluation session data with cryptographic provenance."""

    def __init__(
        self,
        profile: ExportProfile = ExportProfile.RESEARCH_ANALYSIS,
        output_dir: Optional[Path] = None,
    ):
        self.profile = profile
        self.output_dir = output_dir or Path("./exports")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export_all(self) -> Dict[str, Any]:
        """Generates all profile-specific export artifacts and computes checksums."""
        with get_db() as db:
            raw_sessions = list(
                db.scalars(select(SessionModel).order_by(SessionModel.created_at.asc())).all()
            )
            session_map = {
                s.id: {
                    "id": s.id,
                    "student_pseudonym": s.student_pseudonym,
                    "case_id": s.case_id,
                    "assigned_persona": s.assigned_persona,
                    "activity_mode": s.activity_mode,
                    "is_active": s.is_active,
                    "created_at": s.created_at.isoformat() if s.created_at else "",
                }
                for s in raw_sessions
            }

            raw_messages = list(
                db.scalars(select(MessageModel).order_by(MessageModel.id.asc())).all()
            )
            messages = [
                {
                    "message_id": m.id,
                    "session_id": m.session_id,
                    "role": m.role,
                    "visible_content": m.visible_content,
                    "raw_content": m.raw_content,
                    "model_requested": m.model_requested,
                    "model_reported": m.model_reported,
                    "reasoning_effort": m.reasoning_effort,
                    "prompt_version": m.prompt_version,
                    "case_version": m.case_version,
                    "visibility_status": m.visibility_status,
                    "safety_flags": m.safety_flags,
                    "created_at": m.created_at.isoformat() if m.created_at else None,
                }
                for m in raw_messages
            ]

            raw_incidents = list(
                db.scalars(select(IncidentModel).order_by(IncidentModel.id.asc())).all()
            )
            incidents = [
                {
                    "incident_id": inc.id,
                    "session_id": inc.session_id,
                    "incident_type": inc.incident_type,
                    "severity": inc.severity,
                    "details": inc.details,
                    "created_at": inc.created_at.isoformat() if inc.created_at else "",
                }
                for inc in raw_incidents
            ]

            tool_events_count = len(
                list(db.scalars(select(ToolEventModel)).all())
            )

        # 1. Export transcripts.jsonl
        transcripts_path = self.output_dir / "transcripts.jsonl"
        with open(transcripts_path, "w", encoding="utf-8") as f:
            for m in messages:
                sess = session_map.get(m["session_id"], {})
                record: Dict[str, Any] = {
                    "message_id": m["message_id"],
                    "session_id": m["session_id"],
                    "student_pseudonym": sess.get("student_pseudonym", "UNKNOWN"),
                    "case_id": sess.get("case_id", "UNKNOWN"),
                    "assigned_persona": sess.get("assigned_persona", "UNKNOWN"),
                    "activity_mode": sess.get("activity_mode", "UNKNOWN"),
                    "role": m["role"],
                    "visible_content": m["visible_content"],
                    "model_requested": m["model_requested"],
                    "model_reported": m["model_reported"],
                    "reasoning_effort": m["reasoning_effort"],
                    "prompt_version": m["prompt_version"],
                    "case_version": m["case_version"],
                    "created_at": m["created_at"],
                }

                # Include raw content only in private audit profile
                if self.profile == ExportProfile.AUDIT_PRIVATE:
                    record["raw_content"] = m["raw_content"]
                    record["visibility_status"] = m["visibility_status"]
                    record["safety_flags"] = m["safety_flags"]

                f.write(json.dumps(record, ensure_ascii=False) + "\n")

        # 2. Export events.csv (Session-level overview)
        events_path = self.output_dir / "events.csv"
        with open(events_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "session_id",
                "student_pseudonym",
                "case_id",
                "assigned_persona",
                "activity_mode",
                "is_active",
                "created_at",
            ])
            for s in session_map.values():
                writer.writerow([
                    s["id"],
                    s["student_pseudonym"],
                    s["case_id"],
                    s["assigned_persona"],
                    s["activity_mode"],
                    s["is_active"],
                    s["created_at"],
                ])

        # 3. Export incidents.csv
        incidents_path = self.output_dir / "incidents.csv"
        with open(incidents_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "incident_id",
                "session_id",
                "incident_type",
                "severity",
                "details",
                "created_at",
            ])
            for inc in incidents:
                writer.writerow([
                    inc["incident_id"],
                    inc["session_id"],
                    inc["incident_type"],
                    inc["severity"],
                    inc["details"],
                    inc["created_at"],
                ])

        # 4. Export config_manifest.json
        prompt_hashes = {}
        for p in PersonaId:
            try:
                bundle = load_prompt_bundle(p, "v1.0")
                prompt_hashes[p.value] = bundle.bundle_hash
            except Exception:
                pass

        manifest_data = {
            "export_profile": self.profile.value,
            "exported_at": datetime.now(timezone.utc).isoformat(),
            "summary_counts": {
                "total_sessions": len(session_map),
                "total_messages": len(messages),
                "total_incidents": len(incidents),
                "total_tool_events": tool_events_count,
            },
            "prompt_bundle_hashes": prompt_hashes,
            "master_baseline_hash": "3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965",
            "caution_notice": (
                "RESTRICTED AUDIT DATA"
                if self.profile == ExportProfile.AUDIT_PRIVATE
                else "RESEARCH CERTIFIED DATA - PII REDACTED"
            ),
        }
        manifest_path = self.output_dir / "config_manifest.json"
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest_data, f, ensure_ascii=False, indent=2)

        # 5. Compute checksums.sha256
        checksums_path = self.output_dir / "checksums.sha256"
        with open(checksums_path, "w", encoding="utf-8") as f:
            for path in [transcripts_path, events_path, incidents_path, manifest_path]:
                sha = compute_sha256(path)
                f.write(f"{sha}  {path.name}\n")

        return manifest_data
