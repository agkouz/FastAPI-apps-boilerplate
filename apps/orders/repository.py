"""
Order repository - database operations for orders
"""

from sqlalchemy.orm import Session, joinedload
from typing import Optional, List
from .models import Order


class OrderRepository:
    """Repository for Order database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, order_id: int) -> Optional[Order]:
        """Get order by ID with relationships loaded"""
        return (
            self.db.query(Order)
            .options(joinedload(Order.user), joinedload(Order.product))
            .filter(Order.id == order_id)
            .first()
        )
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Order]:
        """Get all orders with pagination"""
        return (
            self.db.query(Order)
            .options(joinedload(Order.user), joinedload(Order.product))
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_user(self, user_id: int) -> List[Order]:
        """Get all orders for a specific user"""
        return (
            self.db.query(Order)
            .options(joinedload(Order.product))
            .filter(Order.user_id == user_id)
            .all()
        )
    
    def create(
        self,
        user_id: int,
        product_id: int,
        quantity: int,
        unit_price: float,
        total_amount: float
    ) -> Order:
        """Create new order"""
        order = Order(
            user_id=user_id,
            product_id=product_id,
            quantity=quantity,
            unit_price=unit_price,
            total_amount=total_amount
        )
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order
    
    def update(self, order: Order) -> Order:
        """Update existing order"""
        self.db.commit()
        self.db.refresh(order)
        return order
