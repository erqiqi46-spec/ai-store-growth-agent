from pydantic import BaseModel


class TrendOut(BaseModel):
    category: str
    city: str
    industry: str
    window_days: int
    growth_rate: float | None
    display_growth: str
    sample_count: int
    viral_rate: float
    trend_score: float
    confidence: str
    recommendation: str


class StoreTrendRadarResponse(BaseModel):
    store_id: str
    trends: list[TrendOut]
