from __future__ import annotations

from datetime import datetime
from statistics import mean, median

from .utils import clamp, safe_div
from .viral_models import FormulaPerformance, PatternExtraction, ViralContent, ViralFormula


class FormulaScoringEngine:
    def score(
        self,
        formulas: list[ViralFormula],
        contents: list[ViralContent],
        patterns: list[PatternExtraction],
        window_start: datetime,
        window_end: datetime,
    ) -> tuple[list[ViralFormula], list[FormulaPerformance]]:
        content_by_id = {content.platform_content_id: content for content in contents}
        performances: list[FormulaPerformance] = []
        scored: list[ViralFormula] = []
        for formula in formulas:
            samples = [content_by_id[content_id] for content_id in formula.sample_content_ids if content_id in content_by_id]
            if not samples:
                continue
            avg_views = mean([content.view_count for content in samples])
            median_views = median([content.view_count for content in samples])
            avg_engagement = mean([self._engagement_rate(content) for content in samples])
            viral_success_rate = mean([1.0 if content.viral_score >= 70 or content.view_count >= median_views else 0.0 for content in samples])
            avg_conversion = self._avg_conversion_signal(formula, samples)
            fatigue = self._fatigue_score(samples, avg_engagement)
            formula.formula_score = self._formula_score(formula, viral_success_rate, avg_conversion, fatigue)
            formula.fatigue_score = fatigue
            performances.append(
                FormulaPerformance(
                    formula_code=formula.formula_code,
                    platform=formula.platform,
                    industry=formula.industry,
                    city=samples[0].city,
                    window_start=window_start,
                    window_end=window_end,
                    sample_count=len(samples),
                    avg_view_count=round(avg_views, 2),
                    median_view_count=round(median_views, 2),
                    avg_engagement_rate=round(avg_engagement, 4),
                    viral_success_rate=round(viral_success_rate, 4),
                    avg_conversion_signal=round(avg_conversion, 4),
                    formula_score=formula.formula_score,
                    fatigue_score=formula.fatigue_score,
                )
            )
            scored.append(formula)
        return sorted(scored, key=lambda f: f.formula_score, reverse=True), performances

    def _formula_score(self, formula: ViralFormula, viral_success_rate: float, conversion: float, fatigue: float) -> float:
        cross_store_reusability = 86 if len(formula.sample_content_ids) >= 2 else 62
        industry_fit = 90
        conversion_score = conversion * 100
        execution_ease = 84 if formula.topic_pattern in {"价格解释型", "老板真心话型", "员工日常型", "顾客见证型"} else 70
        freshness = clamp(100 - fatigue * 0.5)
        compliance_safety = 72 if formula.risk_notes else 90
        score = (
            0.20 * viral_success_rate * 100
            + 0.20 * cross_store_reusability
            + 0.15 * industry_fit
            + 0.15 * conversion_score
            + 0.10 * execution_ease
            + 0.10 * freshness
            + 0.10 * compliance_safety
        )
        return round(clamp(score), 2)

    def _engagement_rate(self, content: ViralContent) -> float:
        weighted = content.like_count + 2 * content.comment_count + 3 * content.share_count + 2 * content.favorite_count
        return safe_div(weighted, max(content.view_count, 1))

    def _avg_conversion_signal(self, formula: ViralFormula, samples: list[ViralContent]) -> float:
        base = 0.35
        if formula.conversion_pattern in {"团购挂载", "评论领券", "私信预约", "到店暗号"}:
            base += 0.25
        if formula.comment_guide_pattern in {"关键词领取", "预约暗号"}:
            base += 0.15
        if mean([content.comment_count for content in samples]) > 100:
            base += 0.10
        return min(base, 1.0)

    def _fatigue_score(self, samples: list[ViralContent], avg_engagement: float) -> float:
        if len(samples) >= 8 and avg_engagement < 0.03:
            return 78.0
        if len(samples) >= 5 and avg_engagement < 0.04:
            return 58.0
        return 22.0
