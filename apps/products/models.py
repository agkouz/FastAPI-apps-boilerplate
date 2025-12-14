"""
Product models - database schema for products app
"""

from sqlalchemy import Column, Integer, String, Float, Boolean
from apps.core.models import TimestampedModel


class Product(TimestampedModel):
    """Product model"""
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
