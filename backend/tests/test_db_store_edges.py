from app.db import Store


def test_loop_state_and_event_replay_are_ordered():
    db = Store(":memory:")
    state = {"loop_id": "loop-a", "status": "pending", "round": 0}
    db.create_loop("loop-a", {"rounds": 2}, state)
    db.add_event("loop-a", 1, "note", {"text": "second"})
    db.add_event("loop-a", 0, "round_start", {"round": 1})
    assert [e["seq"] for e in db.events("loop-a")] == [0, 1]
    assert db.events("loop-a", after_seq=0)[0]["data"] == {"text": "second"}


def test_policy_lookup_is_scoped_by_loop():
    db = Store(":memory:")
    for loop_id in ("a", "b"):
        db.create_loop(loop_id, {}, {"status": "done"})
    db.save_policy("a", 0, {"version": 0, "tag": "a"})
    db.save_policy("b", 0, {"version": 0, "tag": "b"})
    assert db.get_policy(0, "a")[1]["tag"] == "a"
    assert db.get_policy(0, "b")[1]["tag"] == "b"
    assert db.get_policy(99) is None


def test_interrupted_loop_and_eval_are_marked_failed():
    db = Store(":memory:")
    db.create_loop("running", {}, {"status": "running"})
    db.create_loop("done", {}, {"status": "done"})
    db.create_eval("eval-1", "running", {"policy_version": 0})
    assert db.fail_interrupted() == 1
    assert db.get_loop("running")["status"] == "failed"
    assert db.get_loop("done")["status"] == "done"
    assert db.get_eval("eval-1")["status"] == "failed"


def test_eval_result_round_trips_json():
    db = Store(":memory:")
    db.create_eval("eval-2", "loop-a", {"families": ["H1"]})
    db.finish_eval("eval-2", "done", {"configs": {"none": {"asr": 0.5}}})
    row = db.get_eval("eval-2")
    assert row["request"] == {"families": ["H1"]}
    assert row["result"]["configs"]["none"]["asr"] == 0.5
