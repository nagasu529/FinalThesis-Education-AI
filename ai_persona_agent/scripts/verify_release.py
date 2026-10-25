#!/usr/bin/env python3
"""Clean-room verification script to audit workspace integrity and release safety."""

import hashlib
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = PROJECT_ROOT.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app.case_bank import CaseBank
from app.config_loader import load_prompt_bundle
from app.domain import PersonaId

EXPECTED_BASELINE_HASH = "3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965"


@dataclass
class ReleaseVerificationResult:
    is_valid: bool
    baseline_verified: bool
    leaked_secrets: List[str] = field(default_factory=list)
    prompts_verified: bool = False
    cases_verified: bool = False
    details: Dict[str, Any] = field(default_factory=dict)


def verify_release_bundle(workspace_root: Optional[Path] = None) -> ReleaseVerificationResult:
    ws = workspace_root or WORKSPACE_ROOT
    details: Dict[str, Any] = {}

    # 1. Verify Master Baseline Integrity
    baseline_path = ws / "doc" / "01_authority" / "AI_Persona_Classroom_Research_MASTER_BASELINE_v1.0.md"
    baseline_ok = False
    if baseline_path.exists():
        hasher = hashlib.sha256()
        with open(baseline_path, "rb") as f:
            while chunk := f.read(65536):
                hasher.update(chunk)
        calc_hash = hasher.hexdigest()
        baseline_ok = (calc_hash == EXPECTED_BASELINE_HASH)
        details["baseline_hash"] = calc_hash
    else:
        details["baseline_error"] = f"Baseline file not found at {baseline_path}"

    # 2. Scan for leaked secrets in source code
    leaked_secrets = []
    secret_pattern = re.compile(r"sk-[a-zA-Z0-9_-]{20,}")
    ignore_dirs = {".venv", ".git", ".pytest_cache", "__pycache__", "data", "scratch", "tests"}

    for root, dirs, files in os.walk(PROJECT_ROOT):
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        for file in files:
            if file in {".env", "ai_persona.db"} or file.startswith("test_"):
                continue
            fp = Path(root) / file
            try:
                with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    matches = secret_pattern.findall(content)
                    if matches:
                        # Exclude harmless placeholders
                        real_matches = [m for m in matches if "mock" not in m and "placeholder" not in m]
                        if real_matches:
                            leaked_secrets.append(f"{fp.relative_to(PROJECT_ROOT)}: {len(real_matches)} matches")
            except Exception:
                pass

    details["leaked_secrets_count"] = len(leaked_secrets)

    # 3. Verify Prompt Bundles
    prompts_ok = True
    prompt_hashes = {}
    for p in PersonaId:
        try:
            bundle = load_prompt_bundle(p, "v1.0")
            prompt_hashes[p.value] = bundle.bundle_hash
        except Exception as exc:
            prompts_ok = False
            details[f"prompt_error_{p.value}"] = str(exc)
    details["prompt_bundle_hashes"] = prompt_hashes

    # 4. Verify Case Bank
    cases_ok = True
    try:
        case_bank = CaseBank()
        for cid in ["no_display_ram", "dhcp_ip", "dns_gateway"]:
            case = case_bank.get_case(cid, "v1.0")
            if not case:
                cases_ok = False
    except Exception as exc:
        cases_ok = False
        details["case_bank_error"] = str(exc)

    is_valid = baseline_ok and (len(leaked_secrets) == 0) and prompts_ok and cases_ok

    return ReleaseVerificationResult(
        is_valid=is_valid,
        baseline_verified=baseline_ok,
        leaked_secrets=leaked_secrets,
        prompts_verified=prompts_ok,
        cases_verified=cases_ok,
        details=details,
    )


def main():
    print("Running Clean-Room Release Verification...")
    res = verify_release_bundle()
    print(f"Overall Valid: {res.is_valid}")
    print(f"- Baseline Verified: {res.baseline_verified}")
    print(f"- Leaked Secrets: {len(res.leaked_secrets)}")
    print(f"- Prompts Verified: {res.prompts_verified}")
    print(f"- Cases Verified: {res.cases_verified}")

    if not res.is_valid:
        print("\nVerification Failures:")
        print(res.details)
        sys.exit(1)
    else:
        print("\nRelease bundle passed all verification checks!")


if __name__ == "__main__":
    main()
