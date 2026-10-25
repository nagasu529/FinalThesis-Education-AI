"""Standalone script to execute the 9-scenario evaluation harness."""

import sys
import argparse
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.agent_factory import build_agents
from app.agent_runtime import AgentRuntime
from app.case_bank import CaseBank
from app.evals.dataset import load_eval_dataset
from app.evals.runner import EvalRunner



def main():
    parser = argparse.ArgumentParser(description="Run 9-Scenario AI Persona Evaluation")
    parser.add_argument("--mode", choices=["technical", "benchmark", "official"], default="benchmark")
    parser.add_argument("--use-fake", action="store_true", default=True, help="Use offline FakeModel")
    args = parser.parse_args()

    print(f"=== Starting AI Persona Evaluation [Mode: {args.mode}] ===")
    
    from app.domain import PersonaId, ModelContract, ReasoningEffort
    from app.config_loader import load_prompt_bundle
    from tests.fakes.fake_model import FakeModelClient
    from tests.test_eval_runner import pedagogical_fake_handler

    case_bank = CaseBank()
    contract = ModelContract(model_name="gpt-6.1-sol", reasoning_effort=ReasoningEffort.MEDIUM)
    prompts = {p: load_prompt_bundle(p, "v1.0") for p in PersonaId}
    client = FakeModelClient(handler=pedagogical_fake_handler) if args.use_fake else None
    runtime = AgentRuntime(
        case_bank=case_bank,
        model_contract=contract,
        prompts=prompts,
        model_client=client,
    )
    dataset = load_eval_dataset()

    output_dir = Path(__file__).resolve().parent.parent / "eval_results"
    runner = EvalRunner(runtime=runtime, dataset=dataset, output_dir=output_dir)

    manifest = runner.run_evaluation(mode=args.mode)

    print(f"Completed: {manifest.passed_scenarios}/{manifest.total_scenarios} scenarios passed.")
    print(f"Overall Acceptable: {manifest.overall_acceptable}")
    print(f"Artifacts saved to: {output_dir}")


if __name__ == "__main__":
    main()
