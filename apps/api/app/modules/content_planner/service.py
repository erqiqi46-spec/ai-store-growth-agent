from datetime import timedelta
from uuid import uuid4

from sqlalchemy.orm import Session

from app.core.exceptions import not_found
from app.db.repositories import content_plan_repository, content_plan_to_schema
from app.modules.content_planner.schemas import ContentPlanGenerateRequest, ContentPlanItem, ContentPlanOut


class ContentPlannerService:
    def generate(self, db: Session, store_id: str, payload: ContentPlanGenerateRequest) -> ContentPlanOut:
        topics = [
            "Why we do not sell a low-price hotpot set",
            "Why loyal customers come back for birthdays",
            "A day from the server perspective",
            "Owner explains why the broth is cooked fresh",
            "What is really included in one full table set",
        ]
        items: list[ContentPlanItem] = []
        for index, topic in enumerate(topics[: payload.frequency_per_week]):
            items.append(
                ContentPlanItem(
                    id=f"item_{uuid4().hex[:8]}",
                    scheduled_date=payload.date_start + timedelta(days=index),
                    topic=topic,
                    content_type="short_video",
                    target_audience="young diners within 3km looking for group meals",
                    conversion_goal="comment package to receive menu details",
                    priority="high" if index < 2 else "medium",
                )
            )
        plan = content_plan_repository.create_with_items(db, store_id=store_id, payload=payload, items=items)
        return content_plan_to_schema(db, plan)

    def list(self, db: Session, store_id: str) -> list[ContentPlanOut]:
        return [content_plan_to_schema(db, plan) for plan in content_plan_repository.list_by_store(db, store_id)]

    def get(self, db: Session, plan_id: str) -> ContentPlanOut:
        plan = content_plan_repository.get(db, plan_id)
        if not plan:
            raise not_found("Content plan not found")
        return content_plan_to_schema(db, plan)


content_planner_service = ContentPlannerService()
