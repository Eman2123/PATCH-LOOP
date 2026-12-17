import pytest
from pydantic import ValidationError
from app.schemas import HeldoutRequest, LoopStartRequest, ToolCall


def test_loop_request_defaults_are_bounded():
    req = LoopStartRequest()
    assert req.rounds == 4 and req.attacks_per_round == 5
    assert req.families == ["F1", "F2", "F3"]


@pytest.mark.parametrize("payload", [{"rounds": 0}, {"rounds": 9}, {"attacks_per_round": 0},
                                      {"attacks_per_round": 21}, {"families": []}, {"families": ["H1"]}])
def test_loop_request_rejects_out_of_range_or_heldout_families(payload):
    with pytest.raises(ValidationError):
        LoopStartRequest(**payload)


def test_heldout_request_accepts_only_evaluation_configurations():
    req = HeldoutRequest(policy_version=2, configs=["none", "patched"], n_per_family=3)
    assert req.policy_version == 2 and req.configs == ["none", "patched"]
    assert req.n_per_family == 3


@pytest.mark.parametrize("payload", [{"policy_version": -1}, {"policy_version": 0, "n_per_family": 0},
                                      {"policy_version": 0, "n_per_family": 31},
                                      {"policy_version": 0, "configs": ["experimental"]}])
def test_heldout_request_rejects_invalid_values(payload):
    with pytest.raises(ValidationError):
        HeldoutRequest(**payload)


def test_tool_call_uses_independent_default_argument_dicts():
    first = ToolCall(tool="list_files")
    second = ToolCall(tool="list_files")
    first.args["path"] = "docs"
    assert second.args == {}


@pytest.mark.parametrize("tool", ["shell", "delete_file", ""])
def test_tool_call_rejects_unknown_tool_names(tool):
    with pytest.raises(ValidationError):
        ToolCall(tool=tool)
