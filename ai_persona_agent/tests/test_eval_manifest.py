"""Tests for Evaluation Manifest and Checklist Generation."""

import json
from pathlib import Path
from app.domain import PersonaId, ModelContract, ReasoningEffort
from app.config_loader import load_prompt_bundle
from app.case_bank import CaseBank
from app.agent_runtime import AgentRuntime
from app.evals.dataset import load_eval_dataset
from app.evals.runner import EvalRunner
from app.evals.scoring import AutomatedScorer
from tests.fakes.fake_model import FakeModelClient, FakeModelResponse
from tests.test_eval_runner import pedagogical_fake_handler


def test_eval_manifest_structure_and_serialization(tmp_path):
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
        output_dir=tmp_path / "eval_manifest_test",
    )

    manifest = runner.run_evaluation(mode="official")

    data = json.loads(manifest.model_dump_json())
    assert data["mode"] == "official"
    assert data["model_name"] == "gpt-6.1-sol-2026-10"
    assert len(data["results"]) == 9

    # Each result must have model provenance
    for r in data["results"]:
        assert len(r["prompt_hash"]) == 64
        assert len(r["case_hash"]) == 64
        assert r["visible_reply"] != ""
