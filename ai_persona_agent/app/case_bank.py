"""Case bank and read-only evidence access tool."""

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class CaseNotFoundError(Exception):
    """Raised when the requested case ID or version does not exist."""


class EvidenceNotFoundError(Exception):
    """Raised when the requested evidence ID is not allowed or not found in the case."""


class EvidenceItem(BaseModel):
    """A verified piece of observable evidence in a diagnostic case."""

    model_config = ConfigDict(frozen=True)

    evidence_id: str
    name: str
    data: str


class CaseDefinition(BaseModel):
    """Full diagnostic case definition held by the research runtime."""

    model_config = ConfigDict(frozen=True)

    case_id: str
    version: str
    title: str
    observable_symptoms: str
    safety_notes: str
    allowed_evidence: dict[str, EvidenceItem]
    root_cause: str
    verification_criteria: str


def get_default_cases_dir() -> Path:
    """Return default cases directory path."""
    return Path(__file__).resolve().parent.parent / "cases"


class CaseBank:
    """Repository for pre-defined hardware and network diagnostic simulation cases."""

    def __init__(self, cases_dir: Path | None = None):
        self.cases_dir = cases_dir or get_default_cases_dir()
        self._cache: dict[str, CaseDefinition] = {}

    def get_case(self, case_id: str, version: str = "v1.0") -> CaseDefinition:
        """Load and return full case definition."""
        if "_v" in case_id:
            parts = case_id.split("_v")
            clean_case_id = parts[0]
            clean_version = "v" + parts[1]
        else:
            clean_case_id = case_id
            clean_version = version

        cache_key = f"{clean_case_id}_{clean_version}"
        if cache_key in self._cache:
            return self._cache[cache_key]

        file_path = self.cases_dir / f"{clean_case_id}_{clean_version}.json"
        if not file_path.is_file():
            raise CaseNotFoundError(f"Case '{clean_case_id}' version '{clean_version}' not found at {file_path}")

        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise CaseNotFoundError(f"Failed to parse case file {file_path}: {exc}") from exc

        evidence_dict = {}
        for eid, edata in data.get("allowed_evidence", {}).items():
            evidence_dict[eid] = EvidenceItem(
                evidence_id=eid,
                name=edata.get("name", eid),
                data=edata.get("data", ""),
            )

        case = CaseDefinition(
            case_id=data["case_id"],
            version=data["version"],
            title=data["title"],
            observable_symptoms=data["observable_symptoms"],
            safety_notes=data.get("safety_notes", ""),
            allowed_evidence=evidence_dict,
            root_cause=data.get("root_cause", ""),
            verification_criteria=data.get("verification_criteria", ""),
        )
        self._cache[cache_key] = case
        return case

    def get_student_case_view(self, case_id: str, version: str = "v1.0") -> dict[str, Any]:
        """Return safe public case view for the student payload without revealing root cause."""
        case = self.get_case(case_id, version)
        return {
            "case_id": case.case_id,
            "version": case.version,
            "title": case.title,
            "observable_symptoms": case.observable_symptoms,
            "safety_notes": case.safety_notes,
            "verification_criteria": case.verification_criteria,
            "available_evidence_keys": list(case.allowed_evidence.keys()),
        }

    def request_evidence(
        self, case_id: str, evidence_id: str, version: str = "v1.0"
    ) -> EvidenceItem:
        """Retrieve a specific piece of evidence from the allowed case bank.

        Fails closed with EvidenceNotFoundError if evidence_id is not in the case allowlist.
        """
        case = self.get_case(case_id, version)
        if evidence_id not in case.allowed_evidence:
            raise EvidenceNotFoundError(
                f"Evidence '{evidence_id}' is not permitted or does not exist for case '{case_id}'"
            )
        return case.allowed_evidence[evidence_id]

    def list_cases(self) -> dict[str, CaseDefinition]:
        """Discover and load all registered cases in the cases directory."""
        cases = {}
        for file_path in sorted(self.cases_dir.glob("*_v*.json")):
            # extract case_id and version: e.g. no_display_ram_v1.0.json
            stem = file_path.stem
            if "_v" in stem:
                parts = stem.split("_v")
                case_id = parts[0]
                version = "v" + parts[1]
                try:
                    cases[case_id] = self.get_case(case_id, version)
                except Exception:
                    continue
        return cases

    def get_case_hash(self, case_id: str, version: str = "v1.0") -> str:
        """Calculate SHA-256 hash of the case file content."""
        import hashlib
        if "_v" in case_id:
            parts = case_id.split("_v")
            clean_case_id = parts[0]
            clean_version = "v" + parts[1]
        else:
            clean_case_id = case_id
            clean_version = version

        file_path = self.cases_dir / f"{clean_case_id}_{clean_version}.json"
        if not file_path.is_file():
            raise CaseNotFoundError(f"Case '{clean_case_id}' version '{clean_version}' not found")
        content = file_path.read_text(encoding="utf-8")
        return hashlib.sha256(content.encode("utf-8")).hexdigest()
