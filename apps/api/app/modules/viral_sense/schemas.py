from pydantic import BaseModel


class ViralFormulaRecommendation(BaseModel):
    formula_name: str
    score: float
    why_recommend: str
    today_topic: str
    opening: str
    twist: str
    ending: str
    comment_guide: str
    conversion_action: str
    risk_notes: list[str]


class ViralFormulaRecommendationResponse(BaseModel):
    recommendations: list[ViralFormulaRecommendation]
