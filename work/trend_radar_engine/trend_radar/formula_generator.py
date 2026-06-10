from __future__ import annotations

from collections import defaultdict

from .utils import content_fingerprint
from .viral_models import PatternExtraction, ViralContent, ViralFormula


class FormulaGenerator:
    def generate(self, contents: list[ViralContent], patterns: list[PatternExtraction]) -> list[ViralFormula]:
        content_by_id = {content.platform_content_id: content for content in contents}
        groups: dict[tuple[str, str, str, str], list[PatternExtraction]] = defaultdict(list)
        for pattern in patterns:
            content = content_by_id[pattern.content_id]
            key = (
                content.platform,
                content.industry,
                pattern.topic_pattern,
                pattern.conversion_pattern,
            )
            groups[key].append(pattern)
        formulas: list[ViralFormula] = []
        for key, grouped in groups.items():
            platform, industry, topic, conversion = key
            emotion = self._mode([pattern.emotion_pattern for pattern in grouped])
            opening = self._mode([pattern.opening_pattern for pattern in grouped])
            twist = self._mode([pattern.twist_pattern for pattern in grouped])
            guide = self._mode([pattern.comment_guide_pattern for pattern in grouped])
            ending = self._mode([pattern.ending_pattern for pattern in grouped])
            formula_code = content_fingerprint(*key)[:16]
            formulas.append(
                ViralFormula(
                    formula_name=self._formula_name(topic, opening, conversion),
                    formula_code=formula_code,
                    industry=industry,
                    platform=platform,
                    topic_pattern=topic,
                    emotion_pattern=emotion,
                    opening_pattern=opening,
                    twist_pattern=twist,
                    ending_pattern=ending,
                    comment_guide_pattern=guide,
                    conversion_pattern=conversion,
                    formula_description=self._description(topic, emotion, opening, twist, conversion),
                    formula_template=self._template(topic, opening, twist, ending, guide, conversion),
                    suitable_industries=self._suitable_industries(industry, conversion),
                    suitable_goals=self._suitable_goals(conversion),
                    risk_notes=self._risk_notes(topic, conversion),
                    sample_content_ids=[pattern.content_id for pattern in grouped],
                )
            )
        return formulas

    def _mode(self, values: list[str]) -> str:
        counts: dict[str, int] = {}
        for value in values:
            counts[value] = counts.get(value, 0) + 1
        return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[0][0]

    def _formula_name(self, topic: str, opening: str, conversion: str) -> str:
        if topic == "价格解释型":
            return "反常识价格解释公式" if opening == "反常识开头" else "透明价格解释公式"
        if topic == "顾客见证型":
            return "顾客真实故事公式"
        if topic == "老板真心话型":
            return "老板真心话公式"
        if topic == "员工日常型":
            return "员工真实日常公式"
        return f"{topic}+{conversion}公式"

    def _description(self, topic: str, emotion: str, opening: str, twist: str, conversion: str) -> str:
        return f"用{opening}制造停留，以{topic}承接用户兴趣，通过{twist}提供信息增量，最后用{conversion}完成转化。核心情绪是{emotion}。"

    def _template(self, topic: str, opening: str, twist: str, ending: str, guide: str, conversion: str) -> dict[str, str]:
        if topic == "价格解释型":
            return {
                "opening": "我真的不建议你只看低价套餐。",
                "twist": "真正影响体验的是菜量、锅底和服务有没有缩水。",
                "ending": "想看真实菜单，评论“套餐”。",
                "comment_guide": "关键词领取",
                "conversion_action": "团购套餐/到店福利",
            }
        if topic == "顾客见证型":
            return {
                "opening": "这个顾客已经连续几年都来我们店。",
                "twist": "他不是因为我们最便宜，而是因为每次体验都稳定。",
                "ending": "想找适合聚餐的地方，评论“聚餐”。",
                "comment_guide": guide,
                "conversion_action": conversion,
            }
        return {
            "opening": opening,
            "twist": twist,
            "ending": ending,
            "comment_guide": guide,
            "conversion_action": conversion,
        }

    def _suitable_industries(self, industry: str, conversion: str) -> list[str]:
        if conversion in {"团购挂载", "评论领券", "到店暗号"}:
            return list(dict.fromkeys([industry, "火锅", "烧烤", "餐饮", "美容", "健身"]))
        return list(dict.fromkeys([industry, "美容", "健身", "教育", "房产", "汽修"]))

    def _suitable_goals(self, conversion: str) -> list[str]:
        if conversion in {"团购挂载", "评论领券", "到店暗号"}:
            return ["团购", "到店", "拉新"]
        if conversion in {"私信预约", "免费检测", "体验课"}:
            return ["预约", "办卡", "咨询"]
        return ["拉新", "信任"]

    def _risk_notes(self, topic: str, conversion: str) -> list[str]:
        notes = []
        if topic in {"顾客见证型", "真实故事型"}:
            notes.append("顾客出镜和真实经历需获得授权。")
        if topic == "价格解释型":
            notes.append("不要攻击同行，价格和套餐信息必须真实。")
        if conversion in {"团购挂载", "评论领券", "到店暗号"}:
            notes.append("优惠承诺需与门店实际政策一致。")
        return notes
