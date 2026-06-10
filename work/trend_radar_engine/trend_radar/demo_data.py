from __future__ import annotations

from datetime import datetime, timedelta

from .classifier import RuleBasedContentClassifier
from .models import MetricsSnapshot, RawContentItem


def build_demo_items(now: datetime) -> tuple[list[RawContentItem], list[MetricsSnapshot], list[MetricsSnapshot]]:
    items: list[RawContentItem] = []
    current_snapshots: list[MetricsSnapshot] = []
    previous_snapshots: list[MetricsSnapshot] = []
    categories = [
        ("顾客故事", "老顾客生日又来吃火锅", 16, 8, 28000, 6800),
        ("员工故事", "服务员下班前说的一句真心话", 14, 7, 22000, 6200),
        ("老板故事", "老板解释为什么不做低价锅底", 12, 7, 20000, 6500),
        ("产品/菜品展示", "今日毛肚和牛肉菜品展示", 9, 15, 9000, 14000),
        ("环境展示", "包间环境和门头展示", 8, 13, 7800, 12000),
    ]
    for category, title, current_count, previous_count, current_views, previous_views in categories:
        for idx in range(current_count):
            cid = f"cur-{category}-{idx}"
            item = RawContentItem(
                platform="douyin",
                platform_content_id=cid,
                author_id=f"author-{idx % 6}",
                author_name=f"成都火锅账号{idx % 6}",
                publish_time=now - timedelta(days=idx % 7, hours=idx),
                city="成都",
                geo_hint="春熙路",
                industry_hint="火锅",
                title=title,
                caption=f"{title}，成都火锅同城推荐，评论生日领取福利",
                hashtags=["成都火锅", "同城美食", category],
                duration=35,
                poi_name="示例火锅店",
                comment_samples=["地址在哪里", "生日可以预约吗", "套餐多少钱", "想去"],
            )
            items.append(item)
            current_snapshots.append(
                MetricsSnapshot(
                    content_id=cid,
                    snapshot_time=now - timedelta(hours=idx % 24),
                    view_count=current_views + idx * 1200,
                    like_count=int(current_views * 0.05),
                    comment_count=int(current_views * 0.008),
                    share_count=int(current_views * 0.004),
                    favorite_count=int(current_views * 0.01),
                    completion_rate=0.38,
                    group_buy_clicks=8 + idx,
                    lead_signals=5 + idx % 4,
                )
            )
        for idx in range(previous_count):
            cid = f"prev-{category}-{idx}"
            item = RawContentItem(
                platform="douyin",
                platform_content_id=cid,
                author_id=f"author-{idx % 6}",
                author_name=f"成都火锅账号{idx % 6}",
                publish_time=now - timedelta(days=8 + idx % 7),
                city="成都",
                geo_hint="春熙路",
                industry_hint="火锅",
                title=title,
                caption=f"{title}，成都火锅同城推荐",
                hashtags=["成都火锅", category],
                duration=35,
                poi_name="示例火锅店",
                comment_samples=["地址在哪里", "想去"],
            )
            items.append(item)
            previous_snapshots.append(
                MetricsSnapshot(
                    content_id=cid,
                    snapshot_time=now - timedelta(days=8 + idx % 7),
                    view_count=previous_views + idx * 800,
                    like_count=int(previous_views * 0.035),
                    comment_count=int(previous_views * 0.004),
                    share_count=int(previous_views * 0.002),
                    favorite_count=int(previous_views * 0.006),
                    completion_rate=0.29,
                    group_buy_clicks=2 + idx % 3,
                    lead_signals=1 + idx % 2,
                )
            )
    return items, current_snapshots, previous_snapshots
