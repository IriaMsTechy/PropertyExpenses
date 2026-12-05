from pydantic import BaseModel, Field, field_validator
from typing import Optional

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

    # TODO: The following still need to be added to the model comes from .NET API
    # public List<PropertyOffer> PropertyOffers { get; set; }
    # public List<PropertyExpense> PropertyExpenses { get; set; }
    # public List<PropertyValuation> PropertyValuations { get; set; }

    @field_validator('PostCode')
    def post_code_must_be_valid(cls, v):
        if not v or len(v) >9:
            raise ValueError("Review the PostCode, it must be a valid UK postcode and not exceed 9 characters.")
        return v.upper()  # Normalize to uppercase  