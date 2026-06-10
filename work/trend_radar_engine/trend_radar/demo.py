from __future__ import annotations

from datetime import datetime

from .ai_insights import AIInsightService
from .classifier import RuleBasedContentClassifier
from .demo_data import build_demo_items
from .models import StoreProfile
from .recommender import RecommendationEngine
from .scoring import ViralScoringEngine
from .trend import ClassifiedMetric, TrendCalculationEngine


def run_demo() -> None:
    now = datetime(2026, 6, 10, 10, 0, 0)
    items, current_snapshots, previous_snapshots = build_demo_items(now)
    snapshots = {snapshot.content_id: snapshot for snapshot in [*current_snapshots, *previous_snapshots]}
    classifier = RuleBasedContentClassifier()
    scorer = ViralScoringEngine()
    classifications = {item.platform_content_id: classifier.classify(item) for item in items}
    peer_views = [snapshot.view_count for snapshot in snapshots.values()]
    records: list[ClassifiedMetric] = []
    for item in items:
        snapshot = snapshots[item.platform_content_id]
        viral = scorer.score(item, classifications[item.platform_content_id], snapshot, None, peer_views)
        records.append(
            ClassifiedMetric(
                platform=item.platform,
                author_id=item.author_id,
                classification=classifications[item.platform_content_id],
                snapshot=snapshot,
                viral_score=viral,
            )
        )
    trends = TrendCalculationEngine(min_sample_size=6).calculate(records, window_end=now, window_size_days=7)
    store = StoreProfile(
        store_id="store-hotpot-001",
        industry="火锅",
        city="成都",
        district="锦江区",
        business_area="春熙路",
        avg_order_value=118,
        main_products=["牛油火锅", "毛肚"],
        target_audience="3公里内准备聚餐、生日、夜宵的年轻用户",
        ip_type="老板真诚型",
        business_goal="团购",
        platform_accounts={"douyin": "demo"},
    )
    recommendations = RecommendationEngine().recommend(store, trends, limit=3)
    insight = AIInsightService()
    print("=== Trend Radar ===")
    for trend in trends:
        print(
            f"{trend.city}{trend.industry} | {trend.category}: {trend.display_growth} "
            f"score={trend.trend_score} samples={trend.sample_count}/{trend.previous_sample_count}"
        )
    print("\n=== Recommendations ===")
    for recommendation in recommendations:
        print(insight.explain_recommendation(recommendation, store))


if __name__ == "__main__":
    run_demo()
