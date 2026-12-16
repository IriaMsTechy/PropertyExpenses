from pydantic import BaseModel, Field, field_validator
from typing import Optional
from .PropertyOfferModel import PropertyOffer
from .PropertyExpenseModel import PropertyExpense
from .PropertyValuationModel import PropertyValuation

class PropertyModel(BaseModel):
    Id: Optional[str] = None
    PostCode: str =Field(..., max_length=9)
    Address: Optional[str] = None
    City: Optional[str] = None
    NumberOfBedrooms: int = Field(..., ge=1)
    NumberOfBathrooms: int = Field(..., ge=1)
    NumberOfCommonRooms: int = Field(..., ge=1)
    HasParking: bool
    Owned: bool
    FactoryMonthlyCost: float = Field(0, ge=0)
    PropertyOffers: list[PropertyOffer] = []
    PropertyExpenses: list[PropertyExpense] = []
    PropertyValuations: list[PropertyValuation] = []

    @field_validator('PostCode')
    def post_code_must_be_valid(cls, v):
        if not v or len(v) >9:
            raise ValueError("Review the PostCode, it must be a valid UK postcode and not exceed 9 characters.")
        return v.upper()  # Normalize to uppercase  