from __future__ import annotations

from .models import StoreProfile, StoreRecommendation, TrendBucket


class AIInsightService:
    """Structured deterministic insight layer.

    Production can replace this with an LLM call that must preserve the same
    output contract.
    """

    def explain_trend(self, trend: TrendBucket) -> dict[str, object]:
        return {
            "trend_summary": f"{trend.category}内容近{trend.window_size_days}天{trend.display_growth}",
            "why_it_rises": self._why(trend),
            "suitable_stores": [trend.industry],
            "not_suitable_for": ["缺少真实素材的门店"] if trend.category == "顾客故事" else [],
            "confidence": trend.confidence,
            "sample_count": trend.sample_count,
        }

    def explain_recommendation(self, recommendation: StoreRecommendation, store: StoreProfile) -> dict[str, object]:
        return {
            "trend_summary": recommendation.recommendation_reason,
            "shooting_angle": recommendation.recommendation_title,
            "target_audience": recommendation.target_audience,
            "shooting_plan": recommendation.shooting_suggestion,
            "conversion_strategy": recommendation.conversion_action,
            "risk_notes": recommendation.risk_notes,
            "priority": recommendation.priority,
            "recommendation_score": recommendation.recommendation_score,
        }

    def _why(self, trend: TrendBucket) -> str:
        if trend.category == "顾客故事":
            return "该类内容通常带有真实消费场景和信任线索，评论区更容易出现生日、聚餐、想去、地址等转化意图。"
        if trend.category == "员工故事":
            return "员工视角增强门店真实感和亲近感，适合建立同城熟人关系。"
        if trend.category == "老板故事":
            return "老板亲自解释品质、价格或创业经历，能降低用户对商家的不信任。"
        return "该类内容在当前城市和行业维度的互动与发布密度同步上升。"
