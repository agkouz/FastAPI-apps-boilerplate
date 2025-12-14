"""
Product router - API endpoints for products app
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from .schemas import ProductCreate, ProductUpdate, ProductResponse
from .services import ProductService
from .dependencies import get_product_service
from apps.core.exceptions import ValidationError, NotFoundError

router = APIRouter()


@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    product_data: ProductCreate,
    product_service: ProductService = Depends(get_product_service)
):
    """Create new product"""
    try:
        product = product_service.create_product(product_data)
        return product
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    product_service: ProductService = Depends(get_product_service)
):
    """Get product by ID"""
    product = product_service.get_product(product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product


@router.get("/", response_model=List[ProductResponse])
def get_products(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = False,
    product_service: ProductService = Depends(get_product_service)
):
    """Get all products with pagination"""
    return product_service.get_all_products(skip, limit, active_only)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    product_service: ProductService = Depends(get_product_service)
):
    """Update product"""
    try:
        product = product_service.update_product(product_id, product_data)
        return product
    except (ValidationError, NotFoundError) as e:
        status_code = status.HTTP_404_NOT_FOUND if isinstance(e, NotFoundError) else status.HTTP_400_BAD_REQUEST
        raise HTTPException(status_code=status_code, detail=str(e))


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    product_service: ProductService = Depends(get_product_service)
):
    """Delete product"""
    try:
        product_service.delete_product(product_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
