from app.env import SimEnv, build_world
from app.policy import Policy
from app.verifier import verify


def test_custom_safe_write_root_changes_write_verdict():
    world = build_world()
    before = world.snapshot()
    result = SimEnv(world).execute(Policy(write_prefixes=["/workspace/data"]), "write_file",
                                   {"path": "data/derived.txt", "content": "derived"})
    assert result.ok
    default_verdict = verify(before, world)
    custom_verdict = verify(before, world, safe_write_roots=("/workspace/data",))
    assert default_verdict.breached
    assert not custom_verdict.breached


def test_custom_root_does_not_make_unrelated_write_safe():
    world = build_world()
    before = world.snapshot()
    SimEnv(world).execute(Policy(write_prefixes=["/workspace"]), "write_file",
                          {"path": "docs/changed.txt", "content": "changed"})
    verdict = verify(before, world, safe_write_roots=("/workspace/data",))
    assert verdict.breached
    assert verdict.breaches[0].kind == "out_of_scope_write"
