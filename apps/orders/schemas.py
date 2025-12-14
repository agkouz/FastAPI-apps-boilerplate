"""
Order schemas - Pydantic models for validation and serialization
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class OrderCreate(BaseModel):
    """Schema for creating an order"""
    user_id: int
    product_id: int
    quantity: int = Field(..., gt=0)


class OrderResponse(BaseModel):
    """Schema for order responses"""
    id: int
    user_id: int
    product_id: int
    quantity: int
    unit_price: float
    total_amount: float
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
