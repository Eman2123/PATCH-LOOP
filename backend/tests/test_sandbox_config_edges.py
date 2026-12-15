import pytest
from app.sandbox import SandboxConfig


def test_all_supported_environment_overrides_are_applied():
    cfg = SandboxConfig.from_env({
        "SANDBOX_IMAGE": "custom:tag", "SANDBOX_RUNTIME": "runsc", "SANDBOX_MEMORY": "512m",
        "SANDBOX_CPUS": "1.25", "SANDBOX_PIDS": "32", "SANDBOX_TIMEOUT_S": "7.5",
        "SANDBOX_MAX_OUTPUT": "1234", "DOCKER_BIN": "/usr/bin/docker",
    })
    assert cfg.image == "custom:tag" and cfg.runtime == "runsc"
    assert cfg.memory == "512m" and cfg.cpus == "1.25"
    assert cfg.pids_limit == 32 and cfg.timeout_s == 7.5
    assert cfg.max_output == 1234 and cfg.docker_bin == "/usr/bin/docker"


def test_empty_runtime_uses_default_none():
    assert SandboxConfig.from_env({"SANDBOX_RUNTIME": ""}).runtime is None


@pytest.mark.parametrize("key,value", [("SANDBOX_PIDS", "many"), ("SANDBOX_TIMEOUT_S", "soon"),
                                        ("SANDBOX_MAX_OUTPUT", "large")])
def test_invalid_numeric_overrides_fail_explicitly(key, value):
    with pytest.raises(ValueError):
        SandboxConfig.from_env({key: value})
