from __future__ import annotations

from datetime import datetime

from trend_radar.classifier import RuleBasedContentClassifier
from trend_radar.demo_data import build_demo_items
from trend_radar.models import StoreProfile
from trend_radar.recommender import RecommendationEngine
from trend_radar.scoring import ViralScoringEngine
from trend_radar.trend import ClassifiedMetric, TrendCalculationEngine


def build_records():
    now = datetime(2026, 6, 10, 10, 0, 0)
    items, current_snapshots, previous_snapshots = build_demo_items(now)
    snapshots = {snapshot.content_id: snapshot for snapshot in [*current_snapshots, *previous_snapshots]}
    classifier = RuleBasedContentClassifier()
    scorer = ViralScoringEngine()
    peer_views = [snapshot.view_count for snapshot in snapshots.values()]
    records = []
    for item in items:
        classification = classifier.classify(item)
        viral = scorer.score(item, classification, snapshots[item.platform_content_id], None, peer_views)
        records.append(ClassifiedMetric(item.platform, item.author_id, classification, snapshots[item.platform_content_id], viral))
    return now, records


def test_classifier_customer_story():
    now, records = build_records()
    customer = next(r for r in records if "顾客故事" in r.snapshot.content_id)
    assert customer.classification.primary_category == "顾客故事"
    assert customer.classification.industry == "火锅"
    assert customer.classification.confidence >= 0.75


def test_trend_growth_positive_and_negative():
    now, records = build_records()
    trends = TrendCalculationEngine(min_sample_size=6).calculate(records, window_end=now)
    by_category = {trend.category: trend for trend in trends}
    assert by_category["顾客故事"].growth_rate is not None
    assert by_category["顾客故事"].growth_rate > 0
    assert by_category["产品/菜品展示"].growth_rate is not None
    assert by_category["产品/菜品展示"].growth_rate < 0


def test_recommendations_are_store_specific():
    now, records = build_records()
    trends = TrendCalculationEngine(min_sample_size=6).calculate(records, window_end=now)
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
    recommendations = RecommendationEngine().recommend(store, trends, limit=3)
    assert recommendations
    assert recommendations[0].store_id == store.store_id
    assert "团购" in recommendations[0].conversion_action


if __name__ == "__main__":
    test_classifier_customer_story()
    test_trend_growth_positive_and_negative()
    test_recommendations_are_store_specific()
    print("All tests passed.")
