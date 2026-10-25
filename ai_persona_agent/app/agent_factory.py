"""Agent factory for assembling persona agents with shared model contracts and limited tools."""

from typing import Any
from pydantic import BaseModel, ConfigDict

from app.domain import ModelContract, PersonaId, PromptBundle


class AgentDefinition(BaseModel):
    """Configuration definition for a specific pedagogical persona agent."""

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    persona_id: PersonaId
    model_contract: ModelContract
    prompt_bundle: PromptBundle
    tools: list[Any]


def build_agents(
    contract: ModelContract,
    prompts: dict[PersonaId, PromptBundle],
    tools: list[Any],
) -> dict[PersonaId, AgentDefinition]:
    """Instantiate and configure the 3 persona agent definitions sharing the exact model policy."""
    agents: dict[PersonaId, AgentDefinition] = {}

    for persona_id in PersonaId:
        if persona_id not in prompts:
            raise ValueError(f"Missing prompt bundle for persona '{persona_id.value}'")

        agents[persona_id] = AgentDefinition(
            persona_id=persona_id,
            model_contract=contract,
            prompt_bundle=prompts[persona_id],
            tools=list(tools),
        )

    return agents
