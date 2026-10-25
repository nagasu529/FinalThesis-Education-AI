"""Domain models, enumerations, and immutable contracts for AI Persona Agent."""

from enum import Enum
from pydantic import BaseModel, ConfigDict, Field


class PersonaId(str, Enum):
    """Pedagogical personas approved in the locked research baseline."""

    FOUNDATION_TUTOR = "foundation_tutor"
    TECHNICIAN = "technician"
    TROUBLESHOOTING_COACH = "troubleshooting_coach"


class RunMode(str, Enum):
    """Execution modes for research runs and benchmarks."""

    OFFICIAL = "official"
    TECHNICAL_REPEAT = "technical_repeat"
    BENCHMARK = "benchmark"


class ActivityMode(str, Enum):
    """Classroom intervention activities across the 5 sessions."""

    BASELINE = "baseline"
    LEARNING = "learning"
    POST = "post"
    TRANSFER = "transfer"


class ReasoningEffort(str, Enum):
    """Reasoning effort levels supported by the target model."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ModelContract(BaseModel):
    """Model execution specifications for research reproducibility."""

    model_config = ConfigDict(frozen=True)

    model_name: str = Field(default="gpt-6.1-sol", min_length=1)
    benchmark_model_name: str = Field(default="gpt-6-astra", min_length=1)
    reasoning_effort: ReasoningEffort = Field(default=ReasoningEffort.MEDIUM)


class PromptBundle(BaseModel):
    """Versioned prompt bundle combining shared policy and persona-specific instructions."""

    model_config = ConfigDict(frozen=True)

    persona_id: PersonaId
    prompt_version: str = Field(min_length=1)
    shared_policy: str = Field(min_length=1)
    persona_policy: str = Field(min_length=1)
    combined_prompt: str = Field(min_length=1)
    shared_policy_hash: str = Field(min_length=64, max_length=64)
    persona_policy_hash: str = Field(min_length=64, max_length=64)
    bundle_hash: str = Field(min_length=64, max_length=64)
