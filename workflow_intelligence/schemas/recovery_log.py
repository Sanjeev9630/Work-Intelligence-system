from pydantic import BaseModel

class RecoveryEvent(BaseModel):

    workflow_id: str

    industry: str

    workflow_pattern: str

    failure_type: str

    recovery_steps: list[str]

    recovery_success: float

    recovery_duration: int

    employee_hourly_rate: float