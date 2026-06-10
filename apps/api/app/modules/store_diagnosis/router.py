from fastapi import APIRouter

from app.modules.store_diagnosis.schemas import StoreDiagnosisRequest, StoreDiagnosisOut
from app.modules.store_diagnosis.service import store_diagnosis_service

router = APIRouter(tags=["store-diagnosis"])


@router.post("/store-diagnosis", response_model=StoreDiagnosisOut)
def diagnose_store(payload: StoreDiagnosisRequest) -> StoreDiagnosisOut:
    return store_diagnosis_service.diagnose(payload)
