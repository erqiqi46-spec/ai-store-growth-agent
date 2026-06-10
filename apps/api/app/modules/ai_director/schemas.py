from pydantic import BaseModel


class ShootingProjectGenerateRequest(BaseModel):
    plan_item_id: str | None = None
    industry: str
    goal: str
    difficulty: str = "simple"
    owner_appearance: bool = True
    staff_available: bool = True
    customer_available: bool = False


class ShootingShotOut(BaseModel):
    id: int | None = None
    shot_order: int
    shot_name: str
    shoot_location: str
    duration_seconds: int
    how_to_shoot: str
    what_to_say: str
    subtitle_text: str
    risk_note: str = ""
    status: str = "pending"


class ShootingProjectOut(BaseModel):
    id: str
    video_topic: str
    total_duration_seconds: int
    required_preparation: list[str]
    shots: list[ShootingShotOut]
