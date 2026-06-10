from __future__ import annotations

from datetime import datetime, timedelta

from .formula_generator import FormulaGenerator
from .formula_recommender import FormulaRecommender
from .formula_scoring import FormulaScoringEngine
from .models import StoreProfile
from .pattern_extractor import PatternExtractor
from .viral_models import ContentTranscript, ViralContent


def build_viral_sense_demo_data(now: datetime) -> tuple[list[ViralContent], dict[str, ContentTranscript], dict[str, list[str]]]:
    specs = [
        (
            "price",
            "我真的不建议你只看19.9火锅双人餐",
            "不是便宜不好，但是你要看清楚菜量、锅底和服务。评论套餐，我发你真实菜单。",
            88000,
            520,
        ),
        (
            "price2",
            "为什么我们不做低价牛油火锅套餐",
            "真正原因是锅底每天现炒，成本降不下来。想看套餐明细，评论套餐。",
            76000,
            430,
        ),
        (
            "customer",
            "这个老顾客连续3年生日都来我们店",
            "他说不是因为我们最便宜，而是每年都记得他的习惯。评论生日，发你生日套餐。",
            94000,
            690,
        ),
        (
            "boss",
            "老板说句实话，开火锅店最怕什么",
            "其实不是没人来，而是你为了便宜把品质做没了。想看真实菜单评论套餐。",
            68000,
            360,
        ),
        (
            "staff",
            "服务员下班前说的一句真心话",
            "今天最开心的是顾客说服务很好。附近想聚餐的评论同城。",
            53000,
            220,
        ),
        (
            "dish",
            "今日毛肚和牛肉菜品展示",
            "新品上桌，环境不错，欢迎来吃。",
            12000,
            18,
        ),
    ]
    contents: list[ViralContent] = []
    transcripts: dict[str, ContentTranscript] = {}
    comments: dict[str, list[str]] = {}
    for idx, (cid, title, asr, views, comment_count) in enumerate(specs):
        content_id = f"viral-{cid}"
        contents.append(
            ViralContent(
                platform="douyin",
                platform_content_id=content_id,
                author_id=f"hotpot-author-{idx % 3}",
                author_name=f"成都火锅账号{idx % 3}",
                title=title,
                caption=asr,
                hashtags=["成都火锅", "同城美食"],
                publish_time=now - timedelta(days=idx * 2),
                city="成都",
                industry="火锅",
                poi_name="示例火锅店",
                duration_seconds=35,
                view_count=views,
                like_count=int(views * 0.055),
                comment_count=comment_count,
                share_count=int(views * 0.006),
                favorite_count=int(views * 0.012),
                completion_rate=0.41,
                viral_score=82 if views > 50000 else 54,
            )
        )
        transcripts[content_id] = ContentTranscript(
            content_id=content_id,
            asr_text=asr,
            opening_text=title,
            middle_text=asr.split("。")[0],
            ending_text=asr.split("。")[-1],
        )
        comments[content_id] = ["多少钱", "地址在哪里", "想去", "套餐还有吗", "怎么预约", "私信我"] if views > 50000 else ["不错", "看着可以"]
    return contents, transcripts, comments


def run_viral_sense_demo() -> None:
    now = datetime(2026, 6, 10, 10, 0, 0)
    contents, transcripts, comments = build_viral_sense_demo_data(now)
    extractor = PatternExtractor()
    extractions = []
    for content in contents:
        extraction, _ = extractor.extract(content, transcripts[content.platform_content_id], comments=comments[content.platform_content_id])
        extractions.append(extraction)
    formulas = FormulaGenerator().generate(contents, extractions)
    scored, _ = FormulaScoringEngine().score(formulas, contents, extractions, now - timedelta(days=30), now)
    store = StoreProfile(
        store_id="store-hotpot-001",
        industry="火锅",
        city="成都",
        district="锦江区",
        business_area="春熙路",
        avg_order_value=118,
        main_products=["牛油火锅"],
        target_audience="3公里内准备聚餐、生日、夜宵的年轻用户",
        ip_type="老板真诚型",
        business_goal="团购",
    )
    recommendations = FormulaRecommender().recommend(store, scored, limit=3)
    print("=== Viral Formula Library ===")
    for formula in scored:
        print(f"{formula.formula_name} score={formula.formula_score} fatigue={formula.fatigue_score} samples={len(formula.sample_content_ids)}")
    print("\n=== Store Recommendations ===")
    for rec in recommendations:
        print(rec.to_contract())


if __name__ == "__main__":
    run_viral_sense_demo()
