from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

class ExpenseModel(BaseModel):
    Id: str = None
    ValuationDate: datetime
    ValuationAmount: float = Field(..., ge=0)
    ValuationAgent: str = Field(None, max_length=100)


    @field_validator('ValuationDate')
    def valuation_date_must_be_valid(cls, v):
        if not isinstance(v, datetime):
            raise ValueError("ValuationDate must be a valid datetime object.")
        return v


