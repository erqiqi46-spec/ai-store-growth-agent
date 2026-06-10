def publish_record(publish_record_id: str) -> dict[str, str]:
    return {"publish_record_id": publish_record_id, "status": "queued"}
