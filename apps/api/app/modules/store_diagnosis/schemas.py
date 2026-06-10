from pydantic import BaseModel


class StoreDiagnosisRequest(BaseModel):
    store_id: str
    industry: str
    city: str
    main_products: list[str] = []
    business_goal: str | None = None


class StoreDiagnosisOut(BaseModel):
    store_id: str
    growth_score: int
    positioning: str
    content_opportunities: list[str]
    risks: list[str]
    next_actions: list[str]
