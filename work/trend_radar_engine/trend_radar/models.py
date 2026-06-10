from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class RawContentItem:
    platform: str
    platform_content_id: str
    author_id: str
    author_name: str
    publish_time: datetime
    city: str
    geo_hint: str | None
    industry_hint: str | None
    title: str
    caption: str
    hashtags: list[str]
    cover_url: str | None = None
    video_url: str | None = None
    music_id: str | None = None
    duration: int | None = None
    poi_id: str | None = None
    poi_name: str | None = None
    group_buy_info: dict[str, Any] | None = None
    comment_samples: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class MetricsSnapshot:
    content_id: str
    snapshot_time: datetime
    view_count: int
    like_count: int
    comment_count: int
    share_count: int
    favorite_count: int
    completion_rate: float | None = None
    group_buy_clicks: int = 0
    lead_signals: int = 0


@dataclass(frozen=True)
class ContentFeatures:
    content_id: str
    asr_text: str = ""
    ocr_text: str = ""
    visual_tags: list[str] = field(default_factory=list)
    scene_tags: list[str] = field(default_factory=list)
    product_tags: list[str] = field(default_factory=list)
    emotion_tags: list[str] = field(default_factory=list)
    comment_keywords: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class ContentClassification:
    content_id: str
    industry: str
    city: str
    primary_category: str
    secondary_category: str
    content_intent: str
    conversion_intent: str
    confidence: float
    review_status: str = "auto"


@dataclass(frozen=True)
class ViralScore:
    content_id: str
    viral_score: float
    view_score: float
    velocity_score: float
    engagement_score: float
    completion_score: float
    comment_quality_score: float
    replication_score: float
    level: str


@dataclass(frozen=True)
class TrendBucket:
    platform: str
    industry: str
    city: str
    category: str
    secondary_category: str
    window_size_days: int
    window_start: datetime
    window_end: datetime
    sample_count: int
    previous_sample_count: int
    trend_metric: float
    previous_metric: float
    growth_rate: float | None
    display_growth: str
    viral_rate: float
    engagement_rate: float
    trend_score: float
    confidence: str


@dataclass(frozen=True)
class StoreProfile:
    store_id: str
    industry: str
    city: str
    district: str
    business_area: str
    avg_order_value: float
    main_products: list[str]
    target_audience: str
    ip_type: str
    business_goal: str
    platform_accounts: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class StoreRecommendation:
    store_id: str
    trend: TrendBucket
    recommendation_title: str
    recommendation_reason: str
    shooting_suggestion: str
    target_audience: str
    conversion_action: str
    priority: str
    recommendation_score: float
    risk_notes: list[str]
