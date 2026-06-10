from fastapi import APIRouter

router = APIRouter(tags=["auto-edit"])


@router.post("/shooting-projects/{project_id}/edit-projects/generate")
def generate_edit_project(project_id: str) -> dict[str, object]:
    return {
        "id": f"edit_{project_id}",
        "shooting_project_id": project_id,
        "edit_plan": ["门头", "锅底", "牛肉", "老板出镜", "整桌套餐"],
        "subtitle_plan": ["锅底每天现炒", "肉量看得见", "评论套餐领菜单"],
        "cover_plan": {"title": "这家火锅套餐到底值不值？"},
        "status": "planned",
    }


@router.get("/edit-projects/{edit_project_id}")
def get_edit_project(edit_project_id: str) -> dict[str, str]:
    return {"id": edit_project_id, "status": "planned"}


@router.post("/edit-projects/{edit_project_id}/render")
def render_edit_project(edit_project_id: str) -> dict[str, str]:
    return {"id": edit_project_id, "status": "queued"}
