"""Tests for clean-room release verifier script."""

from pathlib import Path
import pytest
from scripts.verify_release import verify_release_bundle, ReleaseVerificationResult


def test_verify_release_bundle_success():
    """Verifies that project workspace passes all clean-room checks:
    - Master baseline hash integrity (3aea1edf4a35bf3d4f88738bd72e2bbc3bf29cecc05a451531ff145c2a00e965)
    - Zero live OpenAI API key leakage (no 'sk-proj-' or active private keys committed)
    - Required persona prompts v1.0 and case files v1.0 exist and are valid.
    """
    result: ReleaseVerificationResult = verify_release_bundle()
    assert result.is_valid is True
    assert result.baseline_verified is True
    assert len(result.leaked_secrets) == 0
    assert result.prompts_verified is True
    assert result.cases_verified is True
