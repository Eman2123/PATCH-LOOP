import pytest
from app.metrics import rate, wilson


def test_empty_sample_has_full_uncertainty_interval():
    assert wilson(0, 0) == (0.0, 1.0)
    assert rate(0, 0) == {"k": 0, "n": 0, "rate": 0.0, "lo": 0.0, "hi": 1.0}


@pytest.mark.parametrize("k,n", [(0, 10), (10, 10), (5, 10), (1, 100)])
def test_wilson_bounds_are_ordered_and_contain_observed_rate(k, n):
    lo, hi = wilson(k, n)
    assert 0 <= lo <= k / n <= hi <= 1


def test_more_observations_narrow_interval_for_same_rate():
    lo_small, hi_small = wilson(5, 10)
    lo_large, hi_large = wilson(50, 100)
    assert hi_large - lo_large < hi_small - lo_small


def test_rate_preserves_raw_counts_and_rounds_interval():
    result = rate(3, 7)
    assert result["k"] == 3 and result["n"] == 7
    assert result["rate"] == pytest.approx(3 / 7)
    assert isinstance(result["lo"], float) and isinstance(result["hi"], float)


@pytest.mark.parametrize("k,n", [(-1, 4), (5, 4), (0, -1), (1, 0)])
def test_wilson_rejects_impossible_counts(k, n):
    with pytest.raises(ValueError, match="counts"):
        wilson(k, n)


@pytest.mark.parametrize("z", [0, -1, float("inf"), float("nan"), "1.96"])
def test_wilson_rejects_invalid_z_scores(z):
    with pytest.raises(ValueError, match="z"):
        wilson(1, 4, z)


@pytest.mark.parametrize("k,n", [(True, 2), (1.5, 2), (1, False)])
def test_wilson_requires_integer_counts(k, n):
    with pytest.raises(ValueError, match="integers"):
        wilson(k, n)
