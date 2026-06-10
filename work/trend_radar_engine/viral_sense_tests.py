from __future__ import annotations

from datetime import datetime, timedelta

from trend_radar.formula_generator import FormulaGenerator
from trend_radar.formula_recommender import FormulaRecommender
from trend_radar.formula_scoring import FormulaScoringEngine
from trend_radar.models import StoreProfile
from trend_radar.pattern_extractor import PatternExtractor
from trend_radar.viral_sense_demo import build_viral_sense_demo_data


def build_pipeline():
    now = datetime(2026, 6, 10, 10, 0, 0)
    contents, transcripts, comments = build_viral_sense_demo_data(now)
    extractor = PatternExtractor()
    extractions = []
    analyses = []
    for content in contents:
        extraction, analysis = extractor.extract(content, transcripts[content.platform_content_id], comments=comments[content.platform_content_id])
        extractions.append(extraction)
        analyses.append(analysis)
    formulas = FormulaGenerator().generate(contents, extractions)
    scored, performances = FormulaScoringEngine().score(formulas, contents, extractions, now - timedelta(days=30), now)
    return contents, extractions, analyses, scored, performances


def test_pattern_extractor_identifies_price_formula_parts():
    contents, extractions, analyses, formulas, performances = build_pipeline()
    price = next(extraction for extraction in extractions if extraction.content_id == "viral-price")
    assert price.topic_pattern == "价格解释型"
    assert price.opening_pattern == "反常识开头"
    assert price.twist_pattern in {"但是型转折", "成本揭秘", "真相揭示"}
    assert price.comment_guide_pattern == "关键词领取"
    assert price.conversion_pattern in {"团购挂载", "评论领券"}
    analysis = next(item for item in analyses if item.content_id == "viral-price")
    assert analysis.commercial_comment_rate > 0.5


def test_formula_generation_and_scoring():
    contents, extractions, analyses, formulas, performances = build_pipeline()
    names = {formula.formula_name for formula in formulas}
    assert "反常识价格解释公式" in names
    assert "顾客真实故事公式" in names
    codes = [formula.formula_code for formula in formulas]
    assert len(codes) == len(set(codes))
    top = max(formulas, key=lambda formula: formula.formula_score)
    assert top.formula_score > 60
    assert performances


def test_formula_recommendation_contract():
    contents, extractions, analyses, formulas, performances = build_pipeline()
    store = StoreProfile(
        store_id="store-hotpot-001",
        industry="火锅",
        city="成都",
        district="锦江区",
        business_area="春熙路",
        avg_order_value=118,
        main_products=["牛油火锅"],
        target_audience="3公里内准备聚餐的年轻用户",
        ip_type="老板真诚型",
        business_goal="团购",
    )
    recommendations = FormulaRecommender().recommend(store, formulas, limit=3)
    assert recommendations
    contract = recommendations[0].to_contract()
    assert contract["formula_name"]
    assert contract["today_topic"]
    assert contract["opening"]
    assert contract["twist"]
    assert contract["ending"]
    assert "团购" in contract["conversion_action"] or "福利" in contract["conversion_action"]


if __name__ == "__main__":
    test_pattern_extractor_identifies_price_formula_parts()
    test_formula_generation_and_scoring()
    test_formula_recommendation_contract()
    print("All viral sense tests passed.")
