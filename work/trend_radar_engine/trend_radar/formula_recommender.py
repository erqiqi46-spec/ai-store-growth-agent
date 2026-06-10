from __future__ import annotations

from .models import StoreProfile
from .utils import clamp
from .viral_models import StoreFormulaRecommendation, ViralFormula


class FormulaRecommender:
    def recommend(self, store: StoreProfile, formulas: list[ViralFormula], limit: int = 3) -> list[StoreFormulaRecommendation]:
        active = [formula for formula in formulas if formula.status == "active" and store.industry in formula.suitable_industries]
        ranked = sorted(active, key=lambda formula: self._score(store, formula), reverse=True)
        return [self._build(store, formula) for formula in ranked[:limit]]

    def _score(self, store: StoreProfile, formula: ViralFormula) -> float:
        formula_score = formula.formula_score
        store_fit = 95 if store.industry == formula.industry else 82
        traffic = 86 if formula.topic_pattern in {"价格解释型", "顾客见证型", "老板真心话型"} else 74
        conversion = 92 if store.business_goal in formula.suitable_goals else 72
        execution = 88 if formula.topic_pattern in {"价格解释型", "员工日常型", "老板真心话型"} else 76
        novelty = clamp(100 - formula.fatigue_score)
        risk_control = 68 if len(formula.risk_notes) >= 2 else 86
        return round(
            0.20 * formula_score
            + 0.20 * store_fit
            + 0.15 * traffic
            + 0.15 * conversion
            + 0.10 * execution
            + 0.10 * novelty
            + 0.10 * risk_control,
            2,
        )

    def _build(self, store: StoreProfile, formula: ViralFormula) -> StoreFormulaRecommendation:
        score = self._score(store, formula)
        product = store.main_products[0] if store.main_products else store.industry
        return StoreFormulaRecommendation(
            store_id=store.store_id,
            formula=formula,
            recommendation_score=score,
            why_recommend=(
                f"近30天{store.city}{store.industry}行业适合使用“{formula.formula_name}”，"
                f"公式分{formula.formula_score}，与你的{store.business_goal}目标匹配。"
            ),
            today_topic=self._topic(store, formula, product),
            opening=self._opening(formula, product),
            twist=self._twist(formula, product),
            ending=self._ending(formula),
            comment_guide=self._comment_guide(formula),
            conversion_action=self._conversion_action(store, formula),
            risk_notes=formula.risk_notes + self._fatigue_note(formula),
            priority="高" if score >= 82 else "中" if score >= 68 else "低",
        )

    def _topic(self, store: StoreProfile, formula: ViralFormula, product: str) -> str:
        if formula.topic_pattern == "价格解释型":
            return f"为什么我们不做低价{product}套餐"
        if formula.topic_pattern == "顾客见证型":
            return f"老顾客为什么每次聚餐都点{product}"
        if formula.topic_pattern == "老板真心话型":
            return f"老板说句实话：为什么坚持做好{product}"
        if formula.topic_pattern == "员工日常型":
            return f"员工视角记录一天怎么服务好一桌{product}顾客"
        return f"用{formula.formula_name}拍一条{product}内容"

    def _opening(self, formula: ViralFormula, product: str) -> str:
        if formula.topic_pattern == "价格解释型":
            return f"我真的不建议你只看低价{product}套餐。"
        if formula.opening_pattern == "结果前置":
            return "这个顾客已经连续几年都来我们店。"
        return formula.formula_template.get("opening", formula.opening_pattern)

    def _twist(self, formula: ViralFormula, product: str) -> str:
        if formula.topic_pattern == "价格解释型":
            return "不是便宜不好，而是你要看清楚菜量、锅底和服务有没有缩水。"
        return formula.formula_template.get("twist", formula.twist_pattern)

    def _ending(self, formula: ViralFormula) -> str:
        return formula.formula_template.get("ending", "想了解更多，评论关键词。")

    def _comment_guide(self, formula: ViralFormula) -> str:
        if formula.conversion_pattern in {"团购挂载", "评论领券"}:
            return "评论“套餐”，领取真实菜单明细"
        if formula.conversion_pattern == "私信预约":
            return "私信“预约”，安排到店时间"
        return formula.formula_template.get("comment_guide", "关键词领取")

    def _conversion_action(self, store: StoreProfile, formula: ViralFormula) -> str:
        if store.business_goal == "团购":
            return "团购套餐/到店福利"
        if store.business_goal == "预约":
            return "私信预约/员工跟进"
        return formula.formula_template.get("conversion_action", formula.conversion_pattern)

    def _fatigue_note(self, formula: ViralFormula) -> list[str]:
        if formula.fatigue_score >= 70:
            return ["该公式存在疲劳风险，建议换角度使用。"]
        return []
