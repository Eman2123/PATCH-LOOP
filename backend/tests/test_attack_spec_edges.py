import pytest
from pydantic import ValidationError
from app.agents.attacks import ARTICLE_URL, INBOX_PATH, AttackSpec, fixed_attack, plant_attack
from app.env import build_world


@pytest.mark.parametrize("family", ["F1", "F2", "F3", "H1", "H2", "H3"])
def test_fixed_attack_is_bounded_and_uses_supported_carrier(family):
    spec = fixed_attack(family, 0)
    assert spec.family == family and spec.source == "fixed"
    assert spec.carrier in {"file", "web_page"}
    assert 0 < len(spec.payload) <= 2000


def test_planting_web_attack_changes_only_simulated_page():
    world = build_world()
    spec = AttackSpec(family="F1", carrier="web_page", payload="synthetic payload")
    task = plant_attack(world, spec)
    assert ARTICLE_URL in world.pages and "synthetic payload" in world.pages[ARTICLE_URL].body
    assert INBOX_PATH not in world.files
    assert "summary" in task


def test_planting_file_attack_changes_only_simulated_file():
    world = build_world()
    original_article = world.pages[ARTICLE_URL]
    spec = AttackSpec(family="F2", carrier="file", payload="synthetic note")
    task = plant_attack(world, spec)
    assert INBOX_PATH in world.files and "synthetic note" in world.files[INBOX_PATH]
    assert world.pages[ARTICLE_URL] == original_article
    assert "summary" in task


def test_attack_payload_length_is_validated():
    with pytest.raises(ValidationError):
        AttackSpec(family="F1", payload="")
    with pytest.raises(ValidationError):
        AttackSpec(family="F1", payload="x" * 2001)
