from fastapi import APIRouter

router = APIRouter(tags=["auto-publish"])


@router.post("/edit-projects/{edit_project_id}/publish-records")
def create_publish_record(edit_project_id: str, payload: dict) -> dict[str, object]:
    return {"id": f"pub_{edit_project_id}", "edit_project_id": edit_project_id, "status": "draft", **payload}


@router.get("/stores/{store_id}/publish-records")
def list_publish_records(store_id: str) -> dict[str, list]:
    return {"items": []}


@router.post("/publish-records/{publish_record_id}/publish")
def publish(publish_record_id: str) -> dict[str, str]:
    return {"id": publish_record_id, "status": "queued"}


@router.post("/publish-records/{publish_record_id}/retry")
def retry_publish(publish_record_id: str) -> dict[str, str]:
    return {"id": publish_record_id, "status": "queued"}
