from __future__ import annotations

from datetime import datetime, timedelta

from .models import ContentClassification, MetricsSnapshot, RawContentItem, ViralScore
from .taxonomy import CONVERSION_KEYWORDS
from .utils import clamp, robust_scale, safe_div


class ViralScoringEngine:
    def score(
        self,
        item: RawContentItem,
        classification: ContentClassification,
        current: MetricsSnapshot,
        previous: MetricsSnapshot | None,
        peer_view_counts: list[int],
    ) -> ViralScore:
        view_score = robust_scale(current.view_count, [float(v) for v in peer_view_counts])
        velocity_score = self._velocity_score(current, previous, item.publish_time)
        engagement_score = self.engagement_rate(current) * 1000
        completion_score = self._completion_score(current)
        comment_quality_score = self._comment_quality_score(item)
        replication_score = self._replication_score(item, classification)
        viral_score = (
            0.25 * view_score
            + 0.20 * velocity_score
            + 0.20 * clamp(engagement_score)
            + 0.15 * completion_score
            + 0.10 * comment_quality_score
            + 0.10 * replication_score
        )
        return ViralScore(
            content_id=item.platform_content_id,
            viral_score=round(clamp(viral_score), 2),
            view_score=round(clamp(view_score), 2),
            velocity_score=round(clamp(velocity_score), 2),
            engagement_score=round(clamp(engagement_score), 2),
            completion_score=round(clamp(completion_score), 2),
            comment_quality_score=round(clamp(comment_quality_score), 2),
            replication_score=round(clamp(replication_score), 2),
            level=self.level(viral_score),
        )

    @staticmethod
    def engagement_rate(snapshot: MetricsSnapshot) -> float:
        weighted = (
            snapshot.like_count
            + 2 * snapshot.comment_count
            + 3 * snapshot.share_count
            + 2 * snapshot.favorite_count
        )
        return safe_div(weighted, max(snapshot.view_count, 1))

    def level(self, score: float) -> str:
        if score >= 90:
            return "S"
        if score >= 80:
            return "A"
        if score >= 70:
            return "B"
        if score >= 60:
            return "C"
        return "D"

    def _velocity_score(
        self,
        current: MetricsSnapshot,
        previous: MetricsSnapshot | None,
        publish_time: datetime,
    ) -> float:
        if previous is None:
            age_hours = max((current.snapshot_time - publish_time).total_seconds() / 3600, 1)
            return clamp(current.view_count / age_hours / 120)
        hours = max((current.snapshot_time - previous.snapshot_time).total_seconds() / 3600, 1)
        view_delta = max(current.view_count - previous.view_count, 0)
        return clamp(view_delta / hours / 100)

    def _completion_score(self, snapshot: MetricsSnapshot) -> float:
        if snapshot.completion_rate is None:
            return 45.0
        return clamp(snapshot.completion_rate * 100)

    def _comment_quality_score(self, item: RawContentItem) -> float:
        text = " ".join(item.comment_samples)
        if not text:
            return 30.0
        hits = sum(1 for keyword in CONVERSION_KEYWORDS if keyword in text)
        return clamp(35 + hits * 12)

    def _replication_score(self, item: RawContentItem, classification: ContentClassification) -> float:
        score = 70.0
        if item.duration and item.duration <= 45:
            score += 10
        if classification.primary_category in {"顾客故事", "员工故事", "老板故事", "避坑科普", "制作过程"}:
            score += 8
        if classification.primary_category in {"探店测评"}:
            score -= 8
        if any(word in item.caption for word in ["航拍", "大片", "剧组", "高成本"]):
            score -= 25
        return clamp(score)
