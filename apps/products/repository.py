"""
Product repository - database operations for products
"""

from sqlalchemy.orm import Session
from typing import Optional, List
from .models import Product


class ProductRepository:
    """Repository for Product database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Get product by ID"""
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100, active_only: bool = False) -> List[Product]:
        """Get all products with pagination"""
        query = self.db.query(Product)
        if active_only:
            query = query.filter(Product.is_active == True)
        return query.offset(skip).limit(limit).all()
    
    def create(self, name: str, price: float, description: str = None, stock: int = 0) -> Product:
        """Create new product"""
        product = Product(
            name=name,
            description=description,
            price=price,
            stock=stock
        )
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def update(self, product: Product) -> Product:
        """Update existing product"""
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def delete(self, product: Product) -> None:
        """Delete product"""
        self.db.delete(product)
        self.db.commit()
