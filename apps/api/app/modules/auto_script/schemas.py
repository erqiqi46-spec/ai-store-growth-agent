from pydantic import BaseModel


class ScriptOut(BaseModel):
    id: str
    title: str
    hook: str
    body: str
    ending: str
    caption: str
    pinned_comment: str
    hashtags: list[str]
