from __future__ import annotations

from collections import Counter

from .pattern_taxonomy import (
    COMMERCIAL_COMMENT_KEYWORDS,
    COMMENT_GUIDE_PATTERNS,
    CONVERSION_PATTERNS,
    EMOTION_PATTERNS,
    ENDING_PATTERNS,
    OPENING_PATTERNS,
    TOPIC_PATTERNS,
    TWIST_PATTERNS,
)
from .viral_models import (
    ContentCommentAnalysis,
    ContentTranscript,
    ContentVisualFeature,
    PatternExtraction,
    ViralContent,
)


class PatternExtractor:
    def extract(
        self,
        content: ViralContent,
        transcript: ContentTranscript | None = None,
        visual: ContentVisualFeature | None = None,
        comments: list[str] | None = None,
    ) -> tuple[PatternExtraction, ContentCommentAnalysis]:
        transcript = transcript or ContentTranscript(content_id=content.platform_content_id, asr_text="")
        visual = visual or ContentVisualFeature(content_id=content.platform_content_id)
        comments = comments or []
        comment_analysis = self.analyze_comments(content.platform_content_id, comments)
        full_text = self._full_text(content, transcript, visual, comment_analysis)
        opening_text = transcript.opening_text or self._first_sentence(transcript.asr_text or content.title)
        ending_text = transcript.ending_text or self._last_sentence(transcript.asr_text or content.caption)
        topic, topic_hits = self._best_topic(content, full_text)
        emotion, emotion_hits = self._best_label(full_text, EMOTION_PATTERNS, "信任")
        opening, opening_hits = self._best_label(opening_text + " " + content.title, OPENING_PATTERNS, "问题开头")
        twist, twist_hits = self._best_label(transcript.middle_text or full_text, TWIST_PATTERNS, "真相揭示")
        ending, ending_hits = self._best_label(ending_text + " " + content.caption, ENDING_PATTERNS, "评论暗号")
        comment_guide, guide_hits = self._best_label(content.caption + " " + ending_text, COMMENT_GUIDE_PATTERNS, "关键词领取")
        conversion, conversion_hits = self._best_label(full_text, CONVERSION_PATTERNS, "评论领券")
        confidence = min(
            0.98,
            0.50
            + 0.04 * min(topic_hits + emotion_hits + opening_hits + twist_hits + ending_hits + guide_hits + conversion_hits, 10)
            + (0.08 if transcript.asr_text else 0.0)
            + (0.05 if comments else 0.0),
        )
        extraction = PatternExtraction(
            content_id=content.platform_content_id,
            topic_pattern=topic,
            emotion_pattern=emotion,
            opening_pattern=opening,
            twist_pattern=twist,
            ending_pattern=ending,
            comment_guide_pattern=comment_guide,
            conversion_pattern=conversion,
            topic_core=self._topic_core(content, topic),
            hook_text=opening_text,
            twist_text=transcript.middle_text or self._extract_signal_sentence(full_text, TWIST_PATTERNS[twist]),
            ending_text=ending_text,
            comment_guide_text=self._comment_guide_text(content, ending_text),
            conversion_action=self._conversion_action(conversion),
            confidence=round(confidence, 3),
        )
        return extraction, comment_analysis

    def analyze_comments(self, content_id: str, comments: list[str]) -> ContentCommentAnalysis:
        text = " ".join(comments)
        conversion_keywords = [kw for kw in COMMERCIAL_COMMENT_KEYWORDS if kw in text]
        high_value = [comment for comment in comments if any(kw in comment for kw in COMMERCIAL_COMMENT_KEYWORDS)]
        question_count = sum(1 for comment in comments if "?" in comment or "？" in comment or any(kw in comment for kw in ["吗", "多少", "哪里", "怎么"]))
        total = max(len(comments), 1)
        keywords = Counter()
        for keyword in COMMERCIAL_COMMENT_KEYWORDS:
            if keyword in text:
                keywords[keyword] += text.count(keyword)
        return ContentCommentAnalysis(
            content_id=content_id,
            comment_keywords=[kw for kw, _ in keywords.most_common(8)],
            high_value_comments=high_value[:10],
            commercial_comment_rate=round(len(high_value) / total, 4),
            question_rate=round(question_count / total, 4),
            sentiment_distribution={"positive": 0.55, "neutral": 0.35, "negative": 0.10},
            conversion_keywords=conversion_keywords,
        )

    def _full_text(
        self,
        content: ViralContent,
        transcript: ContentTranscript,
        visual: ContentVisualFeature,
        comment_analysis: ContentCommentAnalysis,
    ) -> str:
        return " ".join(
            [
                content.title,
                content.caption,
                " ".join(content.hashtags),
                transcript.asr_text,
                transcript.ocr_text,
                transcript.opening_text,
                transcript.middle_text,
                transcript.ending_text,
                visual.cover_text,
                " ".join(visual.visual_tags),
                " ".join(visual.scene_tags),
                " ".join(visual.product_tags),
                " ".join(comment_analysis.comment_keywords),
            ]
        )

    def _best_label(self, text: str, label_map: dict[str, list[str]], default: str) -> tuple[str, int]:
        scores = Counter()
        for label, keywords in label_map.items():
            if label in text:
                scores[label] += 4
            for keyword in keywords:
                if keyword in text:
                    scores[label] += text.count(keyword)
        if not scores:
            return default, 0
        return scores.most_common(1)[0]

    def _best_topic(self, content: ViralContent, full_text: str) -> tuple[str, int]:
        scores = Counter()
        title_and_tags = f"{content.title} {' '.join(content.hashtags)}"
        for label, keywords in TOPIC_PATTERNS.items():
            if label in title_and_tags:
                scores[label] += 6
            for keyword in keywords:
                if keyword in title_and_tags:
                    scores[label] += 4
                elif keyword in full_text:
                    scores[label] += 1
        if not scores:
            return "真实故事型", 0
        return scores.most_common(1)[0]

    def _first_sentence(self, text: str) -> str:
        for sep in ["。", "！", "!", "\n"]:
            if sep in text:
                return text.split(sep)[0]
        return text[:40]

    def _last_sentence(self, text: str) -> str:
        chunks = [chunk.strip() for chunk in text.replace("！", "。").replace("!", "。").split("。") if chunk.strip()]
        return chunks[-1] if chunks else text[-40:]

    def _extract_signal_sentence(self, text: str, signals: list[str]) -> str:
        sentences = [chunk.strip() for chunk in text.replace("！", "。").replace("!", "。").split("。") if chunk.strip()]
        for sentence in sentences:
            if any(signal in sentence for signal in signals):
                return sentence
        return sentences[0] if sentences else ""

    def _topic_core(self, content: ViralContent, topic: str) -> str:
        if topic == "价格解释型":
            return "解释低价套餐背后的真实价值"
        if topic == "顾客见证型":
            return "用真实顾客场景建立信任"
        if topic == "老板真心话型":
            return "老板亲自解释坚持和取舍"
        if topic == "员工日常型":
            return "用员工视角呈现门店真实温度"
        return content.title

    def _comment_guide_text(self, content: ViralContent, ending_text: str) -> str:
        if "评论" in ending_text or "私信" in ending_text:
            return ending_text
        if "套餐" in content.caption or "价格" in content.caption:
            return "评论“套餐”，领取真实菜单明细"
        return "评论关键词，领取同城到店福利"

    def _conversion_action(self, conversion: str) -> str:
        return {
            "团购挂载": "挂载团购套餐并置顶评论说明",
            "评论领券": "评论关键词领取到店福利",
            "私信预约": "引导私信预约并安排员工跟进",
            "到店暗号": "设置到店暗号福利",
            "免费检测": "引导预约免费检测",
            "体验课": "引导预约体验课或体测",
        }.get(conversion, "评论关键词领取福利")
