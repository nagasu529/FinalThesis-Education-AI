from app.agent_factory import build_agents
from app.config_loader import load_prompt_bundle
from app.domain import ModelContract, PersonaId, ReasoningEffort


def test_build_agents_registers_three_distinct_personas():
    contract = ModelContract(model_name="gpt-6.1-sol", reasoning_effort=ReasoningEffort.MEDIUM)
    prompts = {p: load_prompt_bundle(p, "v1.0") for p in PersonaId}

    def dummy_evidence_tool(case_id: str, evidence_id: str):
        pass

    def dummy_escalate_tool(reason: str):
        pass

    tools = [dummy_evidence_tool, dummy_escalate_tool]

    agents = build_agents(contract=contract, prompts=prompts, tools=tools)

    assert set(agents.keys()) == {
        PersonaId.FOUNDATION_TUTOR,
        PersonaId.TECHNICIAN,
        PersonaId.TROUBLESHOOTING_COACH,
    }

    # Verify shared model contract across all 3 agents
    for p_id, agent in agents.items():
        assert agent.model_contract.model_name == "gpt-6.1-sol"
        assert agent.model_contract.reasoning_effort == ReasoningEffort.MEDIUM
        assert agent.persona_id == p_id
        # Verify tool names registered
        tool_names = [t["name"] if isinstance(t, dict) else t.__name__ for t in agent.tools]
        assert "dummy_evidence_tool" in tool_names or "request_case_evidence" in tool_names
        assert len(agent.tools) == 2
