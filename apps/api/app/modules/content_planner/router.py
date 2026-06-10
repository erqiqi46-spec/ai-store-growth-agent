from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.content_planner.schemas import ContentPlanGenerateRequest, ContentPlanOut
from app.modules.content_planner.service import content_planner_service

router = APIRouter(tags=["content-planner"])


@router.post("/stores/{store_id}/content-plans/generate", response_model=ContentPlanOut)
def generate_content_plan(
    store_id: str,
    payload: ContentPlanGenerateRequest,
    db: Session = Depends(get_db),
) -> ContentPlanOut:
    return content_planner_service.generate(db, store_id, payload)


@router.get("/stores/{store_id}/content-plans")
def list_content_plans(store_id: str, db: Session = Depends(get_db)) -> dict[str, list[ContentPlanOut]]:
    return {"items": content_planner_service.list(db, store_id)}


@router.get("/content-plans/{plan_id}", response_model=ContentPlanOut)
def get_content_plan(plan_id: str, db: Session = Depends(get_db)) -> ContentPlanOut:
    return content_planner_service.get(db, plan_id)
