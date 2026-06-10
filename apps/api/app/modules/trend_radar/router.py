from fastapi import APIRouter

from app.modules.trend_radar.schemas import StoreTrendRadarResponse
from app.modules.trend_radar.service import trend_radar_service

router = APIRouter(tags=["trend-radar"])


@router.get("/stores/{store_id}/trend-radar", response_model=StoreTrendRadarResponse)
def get_store_trends(store_id: str) -> StoreTrendRadarResponse:
    return trend_radar_service.for_store(store_id)


@router.post("/stores/{store_id}/trend-radar/refresh", response_model=StoreTrendRadarResponse)
def refresh_store_trends(store_id: str) -> StoreTrendRadarResponse:
    return trend_radar_service.for_store(store_id)


@router.get("/trend-radar/buckets")
def list_buckets() -> dict[str, object]:
    return {"items": trend_radar_service.for_store("demo").trends}
