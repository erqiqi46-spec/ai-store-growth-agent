from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
from statistics import mean, median

from .models import ContentClassification, MetricsSnapshot, TrendBucket, ViralScore
from .scoring import ViralScoringEngine
from .utils import clamp, percentile, safe_div, winsorized


@dataclass(frozen=True)
class ClassifiedMetric:
    platform: str
    author_id: str
    classification: ContentClassification
    snapshot: MetricsSnapshot
    viral_score: ViralScore | None = None


class TrendCalculationEngine:
    def __init__(self, min_sample_size: int = 8, smoothing_value: float = 3.0) -> None:
        self.min_sample_size = min_sample_size
        self.smoothing_value = smoothing_value
        self.scoring = ViralScoringEngine()

    def calculate(
        self,
        records: list[ClassifiedMetric],
        window_end: datetime,
        window_size_days: int = 7,
    ) -> list[TrendBucket]:
        window_start = window_end - timedelta(days=window_size_days)
        previous_start = window_start - timedelta(days=window_size_days)
        current_groups = self._group(self._filter(records, window_start, window_end))
        previous_groups = self._group(self._filter(records, previous_start, window_start))
        buckets: list[TrendBucket] = []
        for key, current in current_groups.items():
            previous = previous_groups.get(key, [])
            buckets.append(
                self._bucket(
                    key=key,
                    current=current,
                    previous=previous,
                    window_start=window_start,
                    window_end=window_end,
                    window_size_days=window_size_days,
                )
            )
        return sorted(buckets, key=lambda bucket: bucket.trend_score, reverse=True)

    def _filter(self, records: list[ClassifiedMetric], start: datetime, end: datetime) -> list[ClassifiedMetric]:
        return [record for record in records if start <= record.snapshot.snapshot_time < end and record.classification.confidence >= 0.75]

    def _group(self, records: list[ClassifiedMetric]) -> dict[tuple[str, str, str, str, str], list[ClassifiedMetric]]:
        groups: dict[tuple[str, str, str, str, str], list[ClassifiedMetric]] = defaultdict(list)
        for record in records:
            c = record.classification
            groups[(record.platform, c.industry, c.city, c.primary_category, c.secondary_category)].append(record)
        return groups

    def _bucket(
        self,
        key: tuple[str, str, str, str, str],
        current: list[ClassifiedMetric],
        previous: list[ClassifiedMetric],
        window_start: datetime,
        window_end: datetime,
        window_size_days: int,
    ) -> TrendBucket:
        platform, industry, city, category, secondary = key
        current_metric = self._trend_metric(current)
        previous_metric = self._trend_metric(previous)
        growth_rate = None
        if len(current) >= self.min_sample_size and len(previous) >= self.min_sample_size:
            growth_rate = safe_div(current_metric - previous_metric, max(previous_metric, self.smoothing_value))
        viral_rate = self._viral_rate(current)
        engagement_rate = mean([self.scoring.engagement_rate(r.snapshot) for r in current]) if current else 0.0
        trend_score = self._trend_score(current, previous, current_metric, previous_metric, engagement_rate)
        confidence = self._confidence(current, previous)
        return TrendBucket(
            platform=platform,
            industry=industry,
            city=city,
            category=category,
            secondary_category=secondary,
            window_size_days=window_size_days,
            window_start=window_start,
            window_end=window_end,
            sample_count=len(current),
            previous_sample_count=len(previous),
            trend_metric=round(current_metric, 2),
            previous_metric=round(previous_metric, 2),
            growth_rate=None if growth_rate is None else round(growth_rate, 4),
            display_growth="样本不足，观察中" if growth_rate is None else f"{growth_rate * 100:+.0f}%",
            viral_rate=round(viral_rate, 4),
            engagement_rate=round(engagement_rate, 4),
            trend_score=round(trend_score, 2),
            confidence=confidence,
        )

    def _trend_metric(self, records: list[ClassifiedMetric]) -> float:
        if not records:
            return 0.0
        views = winsorized([float(r.snapshot.view_count) for r in records])
        total_views = sum(views)
        engagement = mean([self.scoring.engagement_rate(r.snapshot) for r in records])
        viral_rate = self._viral_rate(records)
        conversion_signal = mean([min(r.snapshot.lead_signals + r.snapshot.group_buy_clicks, 50) / 50 for r in records])
        content_count_score = min(len(records) / 50, 1)
        total_views_score = min(total_views / 1_000_000, 1)
        engagement_score = min(engagement / 0.08, 1)
        return (
            100
            * (
                0.30 * content_count_score
                + 0.25 * total_views_score
                + 0.20 * engagement_score
                + 0.15 * viral_rate
                + 0.10 * conversion_signal
            )
        )

    def _viral_rate(self, records: list[ClassifiedMetric]) -> float:
        if not records:
            return 0.0
        view_threshold = percentile([float(r.snapshot.view_count) for r in records], 0.8)
        viral = [
            r
            for r in records
            if (r.viral_score and r.viral_score.viral_score >= 70) or r.snapshot.view_count >= view_threshold
        ]
        return safe_div(len(viral), len(records))

    def _trend_score(
        self,
        current: list[ClassifiedMetric],
        previous: list[ClassifiedMetric],
        current_metric: float,
        previous_metric: float,
        engagement_rate: float,
    ) -> float:
        growth_rate = safe_div(current_metric - previous_metric, max(previous_metric, self.smoothing_value))
        growth_rate_score = clamp((growth_rate + 1) * 50)
        if previous:
            momentum = safe_div(len(current) - len(previous), max(len(previous), self.smoothing_value))
        else:
            momentum = 0.0
        momentum_score = clamp((momentum + 1) * 50)
        engagement_score = clamp(engagement_rate / 0.08 * 100)
        sample_confidence = clamp(min(len(current), 50) / 50 * 100)
        latest_snapshot = max(r.snapshot.snapshot_time for r in current) if current else datetime.min
        freshness_hours = max((datetime.now() - latest_snapshot).total_seconds() / 3600, 0)
        freshness_score = clamp(100 - freshness_hours / 24 * 30)
        return (
            0.35 * growth_rate_score
            + 0.25 * momentum_score
            + 0.20 * engagement_score
            + 0.10 * sample_confidence
            + 0.10 * freshness_score
        )

    def _confidence(self, current: list[ClassifiedMetric], previous: list[ClassifiedMetric]) -> str:
        if len(current) >= 50 and len(previous) >= 50:
            return "高"
        if len(current) >= self.min_sample_size and len(previous) >= self.min_sample_size:
            return "中"
        return "低"
