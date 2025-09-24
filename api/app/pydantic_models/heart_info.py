from pydantic import BaseModel, Field
from datetime import datetime


class HRData(BaseModel):
    value: int = Field(..., ge=0, description="Heart rate value, must be non-negative integer")
    time: datetime

class RRData(BaseModel):
    value: float = Field(..., gt=0, description="RR interval value, must be positive float")
    time: datetime
