from __future__ import annotations

import hashlib
from statistics import median


def clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def safe_div(numerator: float, denominator: float, default: float = 0.0) -> float:
    if denominator == 0:
        return default
    return numerator / denominator


def content_fingerprint(*parts: str) -> str:
    normalized = "|".join(part.strip().lower() for part in parts if part)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    k = (len(ordered) - 1) * p
    floor = int(k)
    ceil = min(floor + 1, len(ordered) - 1)
    if floor == ceil:
        return ordered[floor]
    return ordered[floor] + (ordered[ceil] - ordered[floor]) * (k - floor)


def winsorized(values: list[float], lower_p: float = 0.05, upper_p: float = 0.95) -> list[float]:
    if not values:
        return []
    low = percentile(values, lower_p)
    high = percentile(values, upper_p)
    return [max(low, min(high, value)) for value in values]


def robust_scale(value: float, values: list[float]) -> float:
    if not values:
        return 0.0
    med = median(values)
    p90 = percentile(values, 0.9)
    if p90 <= med:
        return clamp(value / max(p90, 1.0) * 80)
    return clamp((value - med) / (p90 - med) * 50 + 50)
