from pydantic import BaseModel


class AIJobRequest(BaseModel):
    job_type: str
    input: dict


class AIJobResponse(BaseModel):
    job_type: str
    output: dict
    status: str = "completed"
