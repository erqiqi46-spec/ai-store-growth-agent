from datetime import date

from pydantic import BaseModel


class ContentPlanGenerateRequest(BaseModel):
    date_start: date
    date_end: date
    goal: str
    frequency_per_week: int = 5


class ContentPlanItem(BaseModel):
    id: str
    scheduled_date: date
    topic: str
    content_type: str
    target_audience: str
    conversion_goal: str
    priority: str
    status: str = "planned"


class ContentPlanOut(BaseModel):
    id: str
    store_id: str
    plan_name: str
    goal: str
    items: list[ContentPlanItem]
