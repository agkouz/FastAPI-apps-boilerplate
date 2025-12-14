"""
Product dependencies - dependency injection for products app
"""

from fastapi import Depends
from sqlalchemy.orm import Session
from apps.core.dependencies import get_db
from .repository import ProductRepository
from .services import ProductService


def get_product_repository(db: Session = Depends(get_db)) -> ProductRepository:
    """Dependency for ProductRepository"""
    return ProductRepository(db)


def get_product_service(
    product_repo: ProductRepository = Depends(get_product_repository)
) -> ProductService:
    """Dependency for ProductService"""
    return ProductService(product_repo)
