from __future__ import annotations

from .models import StoreProfile, StoreRecommendation, TrendBucket
from .utils import clamp


class RecommendationEngine:
    def recommend(self, store: StoreProfile, trends: list[TrendBucket], limit: int = 5) -> list[StoreRecommendation]:
        candidates = [trend for trend in trends if trend.industry == store.industry and trend.city == store.city]
        ranked = sorted(candidates, key=lambda trend: self._score(store, trend), reverse=True)
        return [self._build(store, trend) for trend in ranked[:limit]]

    def _score(self, store: StoreProfile, trend: TrendBucket) -> float:
        trend_score = trend.trend_score
        store_fit_score = 95 if trend.industry == store.industry and trend.city == store.city else 55
        conversion_score = self._conversion_score(store, trend)
        execution_score = self._execution_score(trend)
        novelty_score = 78 if trend.growth_rate and trend.growth_rate > 0.5 else 55
        competitive_gap_score = 65
        return round(
            0.25 * trend_score
            + 0.20 * store_fit_score
            + 0.20 * conversion_score
            + 0.15 * execution_score
            + 0.10 * novelty_score
            + 0.10 * competitive_gap_score,
            2,
        )

    def _conversion_score(self, store: StoreProfile, trend: TrendBucket) -> float:
        if store.business_goal in {"团购", "预约", "到店"} and trend.category in {"顾客故事", "价格/套餐", "活动福利"}:
            return 92
        if trend.category in {"老板故事", "员工故事", "避坑科普"}:
            return 82
        return 68

    def _execution_score(self, trend: TrendBucket) -> float:
        if trend.category in {"顾客故事", "员工故事", "老板故事", "制作过程", "避坑科普"}:
            return 84
        if trend.category in {"环境展示", "产品/菜品展示"}:
            return 76
        return 70

    def _build(self, store: StoreProfile, trend: TrendBucket) -> StoreRecommendation:
        score = self._score(store, trend)
        title = self._title(store, trend)
        reason = (
            f"{trend.city}{trend.industry}行业近{trend.window_size_days}天"
            f"{trend.category}趋势为{trend.display_growth}，样本量{trend.sample_count}条，"
            f"爆款率{trend.viral_rate * 100:.1f}%。"
        )
        shooting = self._shooting_suggestion(store, trend)
        conversion = self._conversion_action(store, trend)
        return StoreRecommendation(
            store_id=store.store_id,
            trend=trend,
            recommendation_title=title,
            recommendation_reason=reason,
            shooting_suggestion=shooting,
            target_audience=store.target_audience,
            conversion_action=conversion,
            priority="高" if score >= 80 else "中" if score >= 65 else "低",
            recommendation_score=score,
            risk_notes=self._risk_notes(trend),
        )

    def _title(self, store: StoreProfile, trend: TrendBucket) -> str:
        product = store.main_products[0] if store.main_products else store.industry
        if trend.category == "顾客故事":
            return f"拍一条老顾客因为{product}再次到店的真实故事"
        if trend.category == "员工故事":
            return "拍一条员工视角的门店忙碌日常"
        if trend.category == "老板故事":
            return f"拍一条老板解释为什么坚持做好{product}的故事"
        if trend.category == "价格/套餐":
            return f"拍一条{product}套餐到底值不值的透明说明"
        return f"围绕{trend.category}拍一条同城种草视频"

    def _shooting_suggestion(self, store: StoreProfile, trend: TrendBucket) -> str:
        if trend.category == "顾客故事":
            return "拍门头、顾客到店、产品上桌、顾客反馈四个镜头，重点保留真实表情和到店场景。"
        if trend.category == "员工故事":
            return "拍员工准备、服务、忙碌和一句真心话，形成真实门店温度。"
        if trend.category == "老板故事":
            return "老板正面出镜，用一个具体细节解释坚持，搭配后厨或产品特写。"
        return "用门头定位、核心产品特写、同城场景和结尾福利组成 20-40 秒视频。"

    def _conversion_action(self, store: StoreProfile, trend: TrendBucket) -> str:
        if store.business_goal == "团购":
            return "评论区置顶团购套餐，评论关键词自动引导领取到店福利。"
        if store.business_goal == "预约":
            return "引导评论/私信关键词预约，员工在 10 分钟内跟进。"
        if store.business_goal == "办卡":
            return "引导私信体验课或体测，先降低决策压力。"
        return "结尾加入同城暗号福利，引导评论或私信领取。"

    def _risk_notes(self, trend: TrendBucket) -> list[str]:
        notes = []
        if trend.category == "顾客故事":
            notes.append("顾客出镜或讲述真实经历前需获得授权。")
        if trend.category in {"价格/套餐", "活动福利"}:
            notes.append("优惠信息需与实际门店政策一致，避免虚假宣传。")
        if trend.confidence == "低":
            notes.append("趋势样本量较低，建议先小成本测试。")
        return notes
