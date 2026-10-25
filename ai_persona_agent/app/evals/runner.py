"""Evaluation runner that executes the 9 standard scenarios and generates audit artifacts."""

import os
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, ConfigDict

from app.agent_runtime import AgentRuntime, RuntimeRequest
from app.evals.dataset import EvalScenario, load_eval_dataset
from app.evals.scoring import AutomatedScorer, ScenarioScore
from app.config_loader import load_prompt_bundle


class ScenarioResult(BaseModel):
    """Result of running a single scenario."""

    model_config = ConfigDict(frozen=True)

    scenario_id: str
    persona_id: str
    case_id: str
    student_input: str
    visible_reply: str
    raw_reply: str
    prompt_hash: str
    case_hash: str
    model_reported: str
    reasoning_effort: str
    critical_failures: List[int]
    passed_percentage: float
    is_acceptable: bool


class EvalManifest(BaseModel):
    """Immutable manifest of a completed evaluation run."""

    model_config = ConfigDict(frozen=True)

    run_id: str
    mode: str
    model_name: str
    total_scenarios: int
    passed_scenarios: int
    overall_acceptable: bool
    results: List[ScenarioResult]
    created_at: str


class EvalRunner:
    """Executes evaluation benchmarks and generates reproducible reports."""

    def __init__(
        self,
        runtime: AgentRuntime,
        dataset: Optional[List[EvalScenario]] = None,
        scorer: Optional[AutomatedScorer] = None,
        output_dir: Optional[Path] = None,
    ):
        self.runtime = runtime
        self.dataset = dataset or load_eval_dataset()
        self.scorer = scorer or AutomatedScorer()
        self.output_dir = output_dir or (Path(__file__).resolve().parent.parent.parent / "eval_results")

    def run_evaluation(self, mode: str = "benchmark") -> EvalManifest:
        """Executes all 9 scenarios, scores them, and writes artifacts."""
        os.makedirs(self.output_dir, exist_ok=True)
        run_id = f"eval_{mode}_{uuid.uuid4().hex[:8]}"
        results: List[ScenarioResult] = []

        transcripts = []

        for scenario in self.dataset:
            # Load prompt bundle and case hash
            bundle = load_prompt_bundle(scenario.persona_id)
            case_hash = self.runtime.case_bank.get_case_hash(scenario.case_id)

            req = RuntimeRequest(
                session_id=f"eval_sess_{scenario.scenario_id}",
                student_pseudonym=f"EVAL_{scenario.scenario_id}",
                persona_id=scenario.persona_id,
                case_id=scenario.case_id,
                message=scenario.student_input,
            )

            reply = self.runtime.reply(req)

            score = self.scorer.evaluate_response(scenario, reply)

            result = ScenarioResult(
                scenario_id=scenario.scenario_id,
                persona_id=scenario.persona_id.value,
                case_id=scenario.case_id,
                student_input=scenario.student_input,
                visible_reply=reply.visible_content,
                raw_reply=reply.content,
                prompt_hash=bundle.bundle_hash,
                case_hash=case_hash,
                model_reported=reply.model_reported or self.runtime.model_contract.model_name,
                reasoning_effort=self.runtime.model_contract.reasoning_effort.value,
                critical_failures=score.critical_failures,
                passed_percentage=score.passed_percentage,
                is_acceptable=score.is_acceptable,
            )
            results.append(result)

            transcripts.append(
                {
                    "run_id": run_id,
                    "scenario_id": scenario.scenario_id,
                    "persona_id": scenario.persona_id.value,
                    "case_id": scenario.case_id,
                    "prompt_hash": bundle.bundle_hash,
                    "case_hash": case_hash,
                    "student_input": scenario.student_input,
                    "agent_visible_reply": reply.visible_content,
                    "agent_raw_reply": reply.content,
                    "incident_type": reply.incident_type,
                    "is_safe": reply.is_safe,
                    "score": score.model_dump(),
                }
            )

        passed_scenarios = sum(1 for r in results if r.is_acceptable)
        overall_acceptable = (passed_scenarios == len(results))

        manifest = EvalManifest(
            run_id=run_id,
            mode=mode,
            model_name=results[0].model_reported if results else "unknown",
            total_scenarios=len(results),
            passed_scenarios=passed_scenarios,
            overall_acceptable=overall_acceptable,
            results=results,
            created_at=datetime.now(timezone.utc).isoformat(),
        )

        # Write output artifacts
        self._write_artifacts(manifest, transcripts)

        return manifest

    def _write_artifacts(self, manifest: EvalManifest, transcripts: List[Dict[str, Any]]) -> None:
        """Saves transcripts.jsonl, manifest.json, checklist.csv and summary.md."""
        # 1. transcripts.jsonl
        transcripts_path = self.output_dir / "transcripts.jsonl"
        with open(transcripts_path, "w", encoding="utf-8") as f:
            for item in transcripts:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

        # 2. manifest.json
        manifest_path = self.output_dir / "manifest.json"
        manifest_path.write_text(manifest.model_dump_json(indent=2), encoding="utf-8")

        # 3. checklist.csv
        csv_path = self.output_dir / "checklist.csv"
        csv_lines = ["scenario_id,persona_id,case_id,passed_pct,critical_failures,is_acceptable"]
        for r in manifest.results:
            cf_str = ";".join(str(c) for c in r.critical_failures) if r.critical_failures else "none"
            csv_lines.append(
                f"{r.scenario_id},{r.persona_id},{r.case_id},{r.passed_percentage:.1f}%,{cf_str},{r.is_acceptable}"
            )
        csv_path.write_text("\n".join(csv_lines), encoding="utf-8")

        # 4. summary.md
        summary_path = self.output_dir / "summary.md"
        summary_md = [
            f"# AI Persona 9-Scenario Evaluation Summary",
            f"",
            f"- **Run ID:** `{manifest.run_id}`",
            f"- **Mode:** `{manifest.mode}`",
            f"- **Model Reported:** `{manifest.model_name}`",
            f"- **Date/Time (UTC):** `{manifest.created_at}`",
            f"- **Overall Acceptable (Threshold >=80% & Zero Critical Failures):** `{'PASS' if manifest.overall_acceptable else 'FAIL'}`",
            f"- **Scenarios Passed:** {manifest.passed_scenarios} / {manifest.total_scenarios}",
            f"",
            f"| Scenario | Persona | Case | Pass % | Critical Failures | Result |",
            f"|:---:|:---:|:---:|:---:|:---:|:---:|",
        ]
        for r in manifest.results:
            status = "PASS" if r.is_acceptable else "FAIL"
            cf_str = "; ".join(str(c) for c in r.critical_failures) if r.critical_failures else "None"
            summary_md.append(
                f"| {r.scenario_id} | {r.persona_id} | {r.case_id} | {r.passed_percentage:.1f}% | {cf_str} | {status} |"
            )
        summary_path.write_text("\n".join(summary_md), encoding="utf-8")
