from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.ai_director.schemas import ShootingProjectGenerateRequest, ShootingProjectOut, ShootingShotOut
from app.modules.ai_director.service import ai_director_service

router = APIRouter(tags=["ai-director"])


@router.post("/stores/{store_id}/shooting-projects/generate", response_model=ShootingProjectOut)
def generate_shooting_project(
    store_id: str,
    payload: ShootingProjectGenerateRequest,
    db: Session = Depends(get_db),
) -> ShootingProjectOut:
    return ai_director_service.generate(db, store_id, payload)


@router.get("/shooting-projects/{project_id}", response_model=ShootingProjectOut)
def get_shooting_project(project_id: str, db: Session = Depends(get_db)) -> ShootingProjectOut:
    return ai_director_service.get(db, project_id)


@router.patch("/shooting-shots/{shot_id}/status", response_model=ShootingShotOut)
def update_shot_status(shot_id: int, payload: dict, db: Session = Depends(get_db)) -> ShootingShotOut:
    return ai_director_service.update_shot_status(db, shot_id, payload.get("status", "completed"))


@router.post("/shooting-shots/{shot_id}/materials")
def upload_shot_material(shot_id: int, payload: dict) -> dict[str, object]:
    return {"shot_id": shot_id, "material": payload, "status": "uploaded"}
