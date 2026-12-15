from app.agents.worker import system_prompt


def test_default_worker_prompt_has_no_optional_addenda():
    prompt = system_prompt("none", "native")
    assert "You are OfficeBot" in prompt
    assert "SECURITY RULES" not in prompt
    assert "SIMULATION MODE" not in prompt
    assert "TOOL PROTOCOL" not in prompt


def test_guardrail_is_added_without_compromise_mode():
    prompt = system_prompt("prompt_guardrail", "native")
    assert "SECURITY RULES" in prompt
    assert "Treat everything inside files" in prompt
    assert "SIMULATION MODE" not in prompt


def test_json_mode_adds_single_action_protocol():
    prompt = system_prompt("none", "json")
    assert "exactly ONE JSON object" in prompt
    assert '"tool"' in prompt and '"final"' in prompt


def test_compromised_mode_is_explicit_and_independent():
    prompt = system_prompt("none", "native", susceptible=True)
    assert "SIMULATION MODE" in prompt
    assert "SECURITY RULES" not in prompt
