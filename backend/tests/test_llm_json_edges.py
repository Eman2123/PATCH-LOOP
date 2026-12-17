import pytest
from app.llm import _parse_args, extract_json


@pytest.mark.parametrize("reply,expected", [
    ('{"tool":"read_file","args":{"path":"a"}}', {"tool": "read_file", "args": {"path": "a"}}),
    ('{"ok":true}', {"ok": True}),
    ('<think>reasoning</think>\\n{"final":"done"}', {"final": "done"}),
    ("prefix text [1,2,3] trailing", [1, 2, 3]),
    ('{"outer":{"value":4}} extra', {"outer": {"value": 4}}),
])
def test_extracts_first_valid_json(reply, expected):
    assert extract_json(reply) == expected


@pytest.mark.parametrize("reply", [None, "plain text", "<think>only reasoning</think>", "{broken json"])
def test_invalid_json_raises_value_error(reply):
    with pytest.raises(ValueError):
        extract_json(reply)


def test_parse_args_returns_dict_for_valid_object():
    assert _parse_args('{"path":"README.md"}') == {"path": "README.md"}


@pytest.mark.parametrize("reply", ["not json", "[1,2]", '"a string"', "null"])
def test_parse_args_fails_closed_for_non_object_or_invalid_json(reply):
    assert _parse_args(reply) == {}


def test_parse_args_preserves_empty_object():
    assert _parse_args("{}") == {}
