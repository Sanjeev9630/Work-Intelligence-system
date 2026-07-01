from pydantic import BaseModel

class Workflow(BaseModel):
    workflow_id: str
    industry: str
    steps: list[str]
    duration: int
    success_rate: float
