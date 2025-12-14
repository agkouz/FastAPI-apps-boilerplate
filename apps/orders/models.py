"""
Order models - database schema for orders app
"""

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from apps.core.models import TimestampedModel


class Order(TimestampedModel):
    """Order model"""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String, default="pending")  # pending, completed, cancelled
    
    # Relationships (cross-app references)
    user = relationship("User", backref="orders", foreign_keys=[user_id])
    product = relationship("Product", backref="orders", foreign_keys=[product_id])
