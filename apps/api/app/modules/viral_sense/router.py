from fastapi import APIRouter

from app.modules.viral_sense.schemas import ViralFormulaRecommendationResponse
from app.modules.viral_sense.service import viral_sense_service

router = APIRouter(tags=["viral-sense"])


@router.get("/stores/{store_id}/viral-formulas/recommendations", response_model=ViralFormulaRecommendationResponse)
def get_recommendations(store_id: str) -> ViralFormulaRecommendationResponse:
    return viral_sense_service.recommendations(store_id)


@router.get("/viral-formulas")
def list_formulas() -> dict[str, object]:
    return {"items": viral_sense_service.recommendations("demo").recommendations}


@router.get("/viral-formulas/{formula_id}")
def get_formula(formula_id: str) -> dict[str, object]:
    return {"id": formula_id, "formula": viral_sense_service.recommendations("demo").recommendations[0]}


@router.post("/viral-formulas/{formula_id}/feedback")
def create_formula_feedback(formula_id: str, payload: dict) -> dict[str, str]:
    return {"status": "received", "formula_id": formula_id}
