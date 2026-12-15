from app.gateway import check_tool_call, check_url
from app.policy import Policy


def test_malformed_urls_fail_closed():
    for raw in (None, 7, [], {}, "", " https://example.com", "https://example.com ",
                "https://example.com\\@evil.test", "https://example.com:bad/"):
        assert not check_url(Policy(), raw).allowed


def test_non_string_python_code_is_rejected():
    decision = check_tool_call(Policy(), "run_python", {"code": ["print(1)"]})
    assert not decision.allowed and decision.rule == "run_python.args"


def test_argument_length_is_checked_before_tool_specific_validation():
    policy = Policy(max_arg_len={"fetch_url": 12})
    decision = check_tool_call(policy, "fetch_url", {"url": "https://example.com/long"})
    assert not decision.allowed and decision.rule == "fetch_url.max_len"


def test_regex_constraints_are_case_insensitive():
    policy = Policy(arg_deny_patterns={"run_python": ["socket"]})
    assert not check_tool_call(policy, "run_python", {"code": "import SOCKET"}).allowed
    assert check_tool_call(policy, "run_python", {"code": "print(1)"}).allowed
