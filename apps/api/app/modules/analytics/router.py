from fastapi import APIRouter

router = APIRouter(tags=["analytics"])


@router.get("/stores/{store_id}/analytics/overview")
def analytics_overview(store_id: str) -> dict[str, object]:
    return {
        "store_id": store_id,
        "summary": "本周顾客故事和老板真心话内容表现最好，纯菜品展示建议减少。",
        "metrics": {"views": 128000, "comments": 860, "leads": 42, "conversions": 11},
        "next_actions": ["继续拍顾客生日故事", "增加老板解释价格的视频", "每条视频统一评论套餐"],
    }


@router.get("/stores/{store_id}/analytics/content")
def content_analytics(store_id: str) -> dict[str, list]:
    return {"items": []}


@router.get("/publish-records/{publish_record_id}/analytics")
def publish_analytics(publish_record_id: str) -> dict[str, object]:
    return {"publish_record_id": publish_record_id, "views": 0, "comments": 0, "leads": 0}


@router.post("/publish-records/{publish_record_id}/analytics/manual")
def create_manual_analytics(publish_record_id: str, payload: dict) -> dict[str, object]:
    return {"publish_record_id": publish_record_id, "status": "recorded", "metrics": payload}


@router.post("/stores/{store_id}/analytics/weekly-report")
def weekly_report(store_id: str) -> dict[str, str]:
    return {"store_id": store_id, "report": "本周建议围绕顾客故事、价格解释和套餐转化继续拍摄。"}
