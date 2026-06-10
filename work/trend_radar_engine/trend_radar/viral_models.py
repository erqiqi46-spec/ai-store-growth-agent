from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class ViralContent:
    platform: str
    platform_content_id: str
    author_id: str
    author_name: str
    title: str
    caption: str
    hashtags: list[str]
    publish_time: datetime
    city: str
    industry: str
    poi_name: str | None = None
    duration_seconds: int | None = None
    view_count: int = 0
    like_count: int = 0
    comment_count: int = 0
    share_count: int = 0
    favorite_count: int = 0
    completion_rate: float | None = None
    viral_score: float = 0.0


@dataclass(frozen=True)
class ContentTranscript:
    content_id: str
    asr_text: str
    ocr_text: str = ""
    opening_text: str = ""
    middle_text: str = ""
    ending_text: str = ""
    language: str = "zh"


@dataclass(frozen=True)
class ContentVisualFeature:
    content_id: str
    keyframes: list[str] = field(default_factory=list)
    visual_tags: list[str] = field(default_factory=list)
    scene_tags: list[str] = field(default_factory=list)
    people_count: int = 0
    product_tags: list[str] = field(default_factory=list)
    emotion_tags: list[str] = field(default_factory=list)
    cover_text: str = ""


@dataclass(frozen=True)
class ContentCommentAnalysis:
    content_id: str
    comment_keywords: list[str]
    high_value_comments: list[str]
    commercial_comment_rate: float
    question_rate: float
    sentiment_distribution: dict[str, float]
    conversion_keywords: list[str]


@dataclass(frozen=True)
class PatternExtraction:
    content_id: str
    topic_pattern: str
    emotion_pattern: str
    opening_pattern: str
    twist_pattern: str
    ending_pattern: str
    comment_guide_pattern: str
    conversion_pattern: str
    topic_core: str
    hook_text: str
    twist_text: str
    ending_text: str
    comment_guide_text: str
    conversion_action: str
    confidence: float
    model_version: str = "rules-v1"


@dataclass
class ViralFormula:
    formula_name: str
    formula_code: str
    industry: str
    platform: str
    topic_pattern: str
    emotion_pattern: str
    opening_pattern: str
    twist_pattern: str
    ending_pattern: str
    comment_guide_pattern: str
    conversion_pattern: str
    formula_description: str
    formula_template: dict[str, str]
    suitable_industries: list[str]
    suitable_goals: list[str]
    risk_notes: list[str]
    sample_content_ids: list[str]
    formula_score: float = 0.0
    fatigue_score: float = 0.0
    status: str = "active"


@dataclass(frozen=True)
class FormulaPerformance:
    formula_code: str
    platform: str
    industry: str
    city: str
    window_start: datetime
    window_end: datetime
    sample_count: int
    avg_view_count: float
    median_view_count: float
    avg_engagement_rate: float
    viral_success_rate: float
    avg_conversion_signal: float
    formula_score: float
    fatigue_score: float


@dataclass(frozen=True)
class StoreFormulaRecommendation:
    store_id: str
    formula: ViralFormula
    recommendation_score: float
    why_recommend: str
    today_topic: str
    opening: str
    twist: str
    ending: str
    comment_guide: str
    conversion_action: str
    risk_notes: list[str]
    priority: str

    def to_contract(self) -> dict[str, Any]:
        return {
            "formula_name": self.formula.formula_name,
            "why_recommend": self.why_recommend,
            "today_topic": self.today_topic,
            "opening": self.opening,
            "twist": self.twist,
            "ending": self.ending,
            "comment_guide": self.comment_guide,
            "conversion_action": self.conversion_action,
            "risk_notes": self.risk_notes,
            "recommendation_score": self.recommendation_score,
            "priority": self.priority,
        }


@dataclass(frozen=True)
class FormulaFeedback:
    store_id: str
    recommendation_id: str
    formula_code: str
    event_type: str
    published_url: str | None = None
    view_count: int = 0
    like_count: int = 0
    comment_count: int = 0
    lead_count: int = 0
    conversion_count: int = 0
    user_rating: int | None = None
