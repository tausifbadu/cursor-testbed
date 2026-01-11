from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional


# Customer Schemas
class CustomerBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    account_id: str = Field(..., min_length=1, max_length=100)
    meter_id: Optional[str] = Field(None, max_length=100)
    agreement_start_date: Optional[date] = None
    agreement_end_date: Optional[date] = None
    agreement_id: Optional[str] = Field(None, max_length=100)
    address: Optional[str] = None

    @validator('agreement_end_date')
    def validate_dates(cls, v, values):
        if v and 'agreement_start_date' in values and values['agreement_start_date']:
            if v < values['agreement_start_date']:
                raise ValueError('agreement_end_date must be after agreement_start_date')
        return v

    class Config:
        from_attributes = True


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    account_id: Optional[str] = Field(None, min_length=1, max_length=100)
    meter_id: Optional[str] = Field(None, max_length=100)
    agreement_start_date: Optional[date] = None
    agreement_end_date: Optional[date] = None
    agreement_id: Optional[str] = Field(None, max_length=100)
    address: Optional[str] = None

    @validator('agreement_end_date')
    def validate_dates(cls, v, values):
        if v and 'agreement_start_date' in values and values.get('agreement_start_date'):
            if v < values['agreement_start_date']:
                raise ValueError('agreement_end_date must be after agreement_start_date')
        return v


class CustomerResponse(CustomerBase):
    id: int

    class Config:
        from_attributes = True


# Meter Schemas
class MeterBase(BaseModel):
    account_id: str = Field(..., min_length=1, max_length=100)
    total_daily_usage_kwh: float = Field(..., gt=0, description="Daily usage in kWh, must be positive")
    date: date

    class Config:
        from_attributes = True


class MeterCreate(MeterBase):
    pass


class MeterUpdate(BaseModel):
    account_id: Optional[str] = Field(None, min_length=1, max_length=100)
    total_daily_usage_kwh: Optional[float] = Field(None, gt=0)
    date: Optional[date] = None


class MeterResponse(MeterBase):
    id: int

    class Config:
        from_attributes = True
