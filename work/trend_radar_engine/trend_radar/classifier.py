from __future__ import annotations

from collections import Counter

from .models import ContentClassification, ContentFeatures, RawContentItem
from .taxonomy import CATEGORY_KEYWORDS, HOTPOT_SECONDARY, INDUSTRY_KEYWORDS


class RuleBasedContentClassifier:
    """Deterministic baseline classifier.

    In production this sits before a multimodal model and human review queue.
    It provides a transparent fallback and is useful for integration tests.
    """

    def classify(self, item: RawContentItem, features: ContentFeatures | None = None) -> ContentClassification:
        features = features or ContentFeatures(content_id=item.platform_content_id)
        text = self._join_text(item, features)
        industry = item.industry_hint or self._best_label(text, INDUSTRY_KEYWORDS, default="餐饮")[0]
        primary, primary_hits = self._best_category(item, text)
        secondary = self._secondary_label(industry, primary, text)
        confidence = min(0.98, 0.55 + primary_hits * 0.08 + (0.1 if item.industry_hint else 0.0))
        content_intent = self._content_intent(primary)
        conversion_intent = self._conversion_intent(primary, industry)
        return ContentClassification(
            content_id=item.platform_content_id,
            industry=industry,
            city=item.city,
            primary_category=primary,
            secondary_category=secondary,
            content_intent=content_intent,
            conversion_intent=conversion_intent,
            confidence=round(confidence, 3),
            review_status="auto" if confidence >= 0.75 else "needs_review",
        )

    def _join_text(self, item: RawContentItem, features: ContentFeatures) -> str:
        # Content type should be decided by creator-side signals. Comments often
        # contain conversion words such as "price" or "coupon" and can pollute
        # story/category classification.
        return " ".join(
            [
                item.title,
                item.caption,
                " ".join(item.hashtags),
                features.asr_text,
                features.ocr_text,
                " ".join(features.visual_tags),
                " ".join(features.scene_tags),
                " ".join(features.product_tags),
            ]
        )

    def _best_label(self, text: str, keyword_map: dict[str, list[str]], default: str) -> tuple[str, int]:
        scores = Counter()
        for label, keywords in keyword_map.items():
            for keyword in keywords:
                if keyword in text:
                    scores[label] += 1
        if not scores:
            return default, 0
        label, hits = scores.most_common(1)[0]
        return label, hits

    def _best_category(self, item: RawContentItem, text: str) -> tuple[str, int]:
        scores = Counter()
        title_and_tags = f"{item.title} {' '.join(item.hashtags)}"
        for label, keywords in CATEGORY_KEYWORDS.items():
            if label in item.hashtags or label in item.title:
                scores[label] += 5
            for keyword in keywords:
                if keyword in title_and_tags:
                    scores[label] += 3
                elif keyword in text:
                    scores[label] += 1
        if not scores:
            return "本地生活场景", 0
        label, hits = scores.most_common(1)[0]
        return label, hits

    def _secondary_label(self, industry: str, primary: str, text: str) -> str:
        if industry == "火锅" and primary in HOTPOT_SECONDARY:
            for candidate in HOTPOT_SECONDARY[primary]:
                if any(token in text for token in candidate.split("、")) or candidate[:2] in text:
                    return candidate
            return HOTPOT_SECONDARY[primary][0]
        return primary

    def _content_intent(self, primary: str) -> str:
        if primary in {"顾客故事", "老板故事", "员工故事", "避坑科普", "争议回应"}:
            return "信任建立"
        if primary in {"价格/套餐", "活动福利"}:
            return "转化成交"
        if primary in {"产品/菜品展示", "环境展示", "制作过程"}:
            return "种草展示"
        return "本地曝光"

    def _conversion_intent(self, primary: str, industry: str) -> str:
        if primary in {"价格/套餐", "活动福利"}:
            return "团购/预约转化"
        if primary == "顾客故事":
            return "场景预约"
        if industry in {"美容", "健身", "教育", "房产", "汽修"}:
            return "咨询留资"
        return "到店引导"
