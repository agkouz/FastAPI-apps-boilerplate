"""
Order service - business logic for orders app
Demonstrates cross-app communication (using users and products apps)
"""

from typing import List
from .repository import OrderRepository
from .schemas import OrderCreate
from .models import Order
from apps.core.exceptions import ValidationError, NotFoundError
from config import settings

# Cross-app imports
from apps.users.repository import UserRepository
from apps.products.repository import ProductRepository


class OrderService:
    """Service layer for Order business logic with cross-app dependencies"""
    
    def __init__(
        self,
        order_repo: OrderRepository,
        user_repo: UserRepository,  # From users app
        product_repo: ProductRepository  # From products app
    ):
        self.order_repo = order_repo
        self.user_repo = user_repo
        self.product_repo = product_repo
    
    def get_order(self, order_id: int):
        """Get order by ID"""
        return self.order_repo.get_by_id(order_id)
    
    def get_all_orders(self, skip: int = 0, limit: int = 100):
        """Get all orders"""
        return self.order_repo.get_all(skip, limit)
    
    def get_user_orders(self, user_id: int) -> List[Order]:
        """Get all orders for a user"""
        # Business rule: User must exist
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError("User not found")
        
        return self.order_repo.get_by_user(user_id)
    
    def create_order(self, order_data: OrderCreate) -> Order:
        """
        Create order with business logic involving multiple apps:
        - Validate user exists (users app)
        - Validate product exists and has stock (products app)
        - Calculate total amount
        - Create order
        """
        # Business rule: User must exist and be active
        user = self.user_repo.get_by_id(order_data.user_id)
        if not user:
            raise NotFoundError("User not found")
        
        if not user.is_active:
            raise ValidationError("User account is not active")
        
        # Business rule: Product must exist and be active
        product = self.product_repo.get_by_id(order_data.product_id)
        if not product:
            raise NotFoundError("Product not found")
        
        if not product.is_active:
            raise ValidationError("Product is not available")
        
        # Business rule: Check stock availability
        if product.stock < order_data.quantity:
            raise ValidationError(f"Insufficient stock. Available: {product.stock}")
        
        # Business rule: Max quantity per order
        if order_data.quantity > settings.max_order_quantity:
            raise ValidationError(f"Quantity cannot exceed {settings.max_order_quantity}")
        
        # Calculate total amount
        total_amount = order_data.quantity * product.price
        
        # Business rule: Minimum order value
        if total_amount < settings.min_order_value:
            raise ValidationError(f"Order total must be at least ${settings.min_order_value}")
        
        # Create order
        order = self.order_repo.create(
            user_id=order_data.user_id,
            product_id=order_data.product_id,
            quantity=order_data.quantity,
            unit_price=product.price,
            total_amount=total_amount
        )
        
        # Update product stock
        product.stock -= order_data.quantity
        self.product_repo.update(product)
        
        return order
    
    def cancel_order(self, order_id: int) -> Order:
        """Cancel an order and restore stock"""
        order = self.order_repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        
        if order.status == "completed":
            raise ValidationError("Cannot cancel completed orders")
        
        if order.status == "cancelled":
            raise ValidationError("Order is already cancelled")
        
        # Restore product stock
        product = self.product_repo.get_by_id(order.product_id)
        if product:
            product.stock += order.quantity
            self.product_repo.update(product)
        
        order.status = "cancelled"
        return self.order_repo.update(order)
    
    def complete_order(self, order_id: int) -> Order:
        """Mark order as completed"""
        order = self.order_repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        
        if order.status != "pending":
            raise ValidationError("Only pending orders can be completed")
        
        order.status = "completed"
        return self.order_repo.update(order)
