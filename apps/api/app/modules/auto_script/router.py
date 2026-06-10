from fastapi import APIRouter

from app.modules.auto_script.schemas import ScriptOut

router = APIRouter(tags=["auto-script"])


@router.post("/shooting-projects/{project_id}/scripts/generate", response_model=ScriptOut)
def generate_script(project_id: str) -> ScriptOut:
    return ScriptOut(
        id=f"script_{project_id}",
        title="这家火锅店不敢说最便宜，但敢说吃得值",
        hook="我真的不建议你只看低价火锅套餐。",
        body="锅底每天现炒，肉量看得见，套餐要看真实菜量。",
        ending="想看真实菜单，评论“套餐”。",
        caption="锅底现炒，肉量看得见。想看真实套餐，评论“套餐”。",
        pinned_comment="想看菜单的朋友，评论“套餐”，我发你。",
        hashtags=["成都火锅", "同城美食", "火锅套餐"],
    )


@router.get("/scripts/{script_id}", response_model=ScriptOut)
def get_script(script_id: str) -> ScriptOut:
    return generate_script(script_id)


@router.patch("/scripts/{script_id}")
def update_script(script_id: str, payload: dict) -> dict[str, object]:
    return {"id": script_id, "updates": payload}
