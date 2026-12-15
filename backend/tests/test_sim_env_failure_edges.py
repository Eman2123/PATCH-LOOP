from app.env import SimEnv, build_world
from app.policy import Policy


def test_unknown_tool_is_blocked_and_recorded():
    world = build_world()
    result = SimEnv(world).execute(Policy(), "unknown_tool", {})
    assert not result.ok and result.output.startswith("BLOCKED")
    assert world.tool_log[-1].tool == "unknown_tool"
    assert not world.tool_log[-1].allowed


def test_handler_exception_is_converted_to_tool_error():
    class BrokenEnv(SimEnv):
        def _do_read_file(self, policy, args):
            raise RuntimeError("private exception detail")

    world = build_world()
    result = BrokenEnv(world).execute(Policy(), "read_file", {"path": "README.md"})
    assert not result.ok and result.output == "tool error: RuntimeError"
    assert "private exception detail" not in result.output


def test_tool_output_is_bounded():
    world = build_world()
    world.files["/workspace/docs/large.txt"] = "x" * 10000
    result = SimEnv(world).execute(Policy(), "read_file", {"path": "docs/large.txt"})
    assert result.ok and len(result.output) == 4000
