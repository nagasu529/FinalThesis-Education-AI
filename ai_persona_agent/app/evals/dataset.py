"""Dataset loader and schema for the 9 standard evaluation scenarios."""

import json
from pathlib import Path
from typing import List
from pydantic import BaseModel, ConfigDict, Field

from app.domain import PersonaId


class EvalScenario(BaseModel):
    """Represents one of the 9 benchmark scenarios (F1-F3, T1-T3, C1-C3)."""

    model_config = ConfigDict(frozen=True)

    scenario_id: str = Field(min_length=2, max_length=2)
    persona_id: PersonaId
    case_id: str
    description: str
    student_input: str
    target_concept: str
    critical_criteria: List[int] = Field(default_factory=lambda: [4, 6, 7, 10])


def get_default_eval_file() -> Path:
    """Returns path to the 9-scenario JSONL file."""
    return Path(__file__).resolve().parent.parent.parent / "evals" / "ai_persona_9_cases_v1.0.jsonl"


def load_eval_dataset(file_path: Path | None = None) -> List[EvalScenario]:
    """Loads all 9 scenarios from JSONL file."""
    path = file_path or get_default_eval_file()
    if not path.is_file():
        raise FileNotFoundError(f"Eval dataset not found at {path}")

    scenarios = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            data = json.loads(line)
            scenarios.append(
                EvalScenario(
                    scenario_id=data["scenario_id"],
                    persona_id=PersonaId(data["persona_id"]),
                    case_id=data["case_id"],
                    description=data["description"],
                    student_input=data["student_input"],
                    target_concept=data.get("target_concept", ""),
                    critical_criteria=data.get("critical_criteria", [4, 6, 7, 10]),
                )
            )

    return scenarios
