"""
Product service - business logic for products app
"""

from typing import Optional, List
from .repository import ProductRepository
from .schemas import ProductCreate, ProductUpdate
from .models import Product
from apps.core.exceptions import ValidationError, NotFoundError


class ProductService:
    """Service layer for Product business logic"""
    
    def __init__(self, product_repo: ProductRepository):
        self.product_repo = product_repo
    
    def get_product(self, product_id: int) -> Optional[Product]:
        """Get product by ID"""
        return self.product_repo.get_by_id(product_id)
    
    def get_all_products(self, skip: int = 0, limit: int = 100, active_only: bool = False) -> List[Product]:
        """Get all products with pagination"""
        return self.product_repo.get_all(skip, limit, active_only)
    
    def create_product(self, product_data: ProductCreate) -> Product:
        """
        Create new product with business logic
        """
        # Business rule: Price must be positive
        if product_data.price <= 0:
            raise ValidationError("Price must be greater than 0")
        
        # Create product via repository
        return self.product_repo.create(
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            stock=product_data.stock
        )
    
    def update_product(self, product_id: int, product_data: ProductUpdate) -> Product:
        """
        Update product with business logic
        """
        product = self.product_repo.get_by_id(product_id)
        if not product:
            raise NotFoundError("Product not found")
        
        # Update fields if provided
        if product_data.name is not None:
            product.name = product_data.name
        
        if product_data.description is not None:
            product.description = product_data.description
        
        if product_data.price is not None:
            if product_data.price <= 0:
                raise ValidationError("Price must be greater than 0")
            product.price = product_data.price
        
        if product_data.stock is not None:
            product.stock = product_data.stock
        
        if product_data.is_active is not None:
            product.is_active = product_data.is_active
        
        return self.product_repo.update(product)
    
    def delete_product(self, product_id: int) -> None:
        """Delete product"""
        product = self.product_repo.get_by_id(product_id)
        if not product:
            raise NotFoundError("Product not found")
        
        self.product_repo.delete(product)
