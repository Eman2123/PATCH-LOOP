"""Rates with Wilson 95% confidence intervals (honest about small N)."""
from __future__ import annotations

from math import isfinite, sqrt


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if isinstance(k, bool) or isinstance(n, bool) or not isinstance(k, int) or not isinstance(n, int):
        raise ValueError("successes and sample size must be integers")
    if n < 0 or k < 0 or k > n:
        raise ValueError("counts must satisfy 0 <= successes <= sample size")
    if not isinstance(z, (int, float)) or isinstance(z, bool) or not isfinite(z) or z <= 0:
        raise ValueError("z must be a finite positive number")
    if n == 0:
        return 0.0, 1.0
    p = k / n
    denom = 1 + z * z / n
    centre = p + z * z / (2 * n)
    margin = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (centre - margin) / denom), min(1.0, (centre + margin) / denom)


def rate(k: int, n: int) -> dict:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": (k / n) if n else 0.0, "lo": round(lo, 4), "hi": round(hi, 4)}
