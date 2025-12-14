"""
Order dependencies - dependency injection for orders app
Demonstrates how to inject dependencies from other apps
"""

from fastapi import Depends
from sqlalchemy.orm import Session
from apps.core.dependencies import get_db
from .repository import OrderRepository
from .services import OrderService

# Cross-app dependency imports
from apps.users.dependencies import get_user_repository
from apps.users.repository import UserRepository
from apps.products.dependencies import get_product_repository
from apps.products.repository import ProductRepository


def get_order_repository(db: Session = Depends(get_db)) -> OrderRepository:
    """Dependency for OrderRepository"""
    return OrderRepository(db)


def get_order_service(
    order_repo: OrderRepository = Depends(get_order_repository),
    user_repo: UserRepository = Depends(get_user_repository),  # From users app
    product_repo: ProductRepository = Depends(get_product_repository)  # From products app
) -> OrderService:
    """
    Dependency for OrderService
    
    This demonstrates cross-app dependency injection:
    - OrderService needs OrderRepository (same app)
    - OrderService needs UserRepository (from users app)
    - OrderService needs ProductRepository (from products app)
    
    FastAPI's DI system handles all dependencies automatically!
    """
    return OrderService(order_repo, user_repo, product_repo)
