"""
Order router - API endpoints for orders app
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from .schemas import OrderCreate, OrderResponse
from .services import OrderService
from .dependencies import get_order_service
from apps.core.exceptions import ValidationError, NotFoundError

router = APIRouter()


@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(
    order_data: OrderCreate,
    order_service: OrderService = Depends(get_order_service)
):
    """
    Create new order
    
    This endpoint demonstrates cross-app business logic:
    - Validates user from users app
    - Validates product from products app
    - Creates order in orders app
    """
    try:
        order = order_service.create_order(order_data)
        return order
    except (ValidationError, NotFoundError) as e:
        status_code = status.HTTP_404_NOT_FOUND if isinstance(e, NotFoundError) else status.HTTP_400_BAD_REQUEST
        raise HTTPException(status_code=status_code, detail=str(e))


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    order_service: OrderService = Depends(get_order_service)
):
    """Get order by ID"""
    order = order_service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return order


@router.get("/", response_model=List[OrderResponse])
def get_orders(
    skip: int = 0,
    limit: int = 100,
    order_service: OrderService = Depends(get_order_service)
):
    """Get all orders with pagination"""
    return order_service.get_all_orders(skip, limit)


@router.get("/user/{user_id}", response_model=List[OrderResponse])
def get_user_orders(
    user_id: int,
    order_service: OrderService = Depends(get_order_service)
):
    """Get all orders for a specific user (cross-app query)"""
    try:
        return order_service.get_user_orders(user_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{order_id}/complete", response_model=OrderResponse)
def complete_order(
    order_id: int,
    order_service: OrderService = Depends(get_order_service)
):
    """Mark order as completed"""
    try:
        order = order_service.complete_order(order_id)
        return order
    except (ValidationError, NotFoundError) as e:
        status_code = status.HTTP_404_NOT_FOUND if isinstance(e, NotFoundError) else status.HTTP_400_BAD_REQUEST
        raise HTTPException(status_code=status_code, detail=str(e))


@router.post("/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(
    order_id: int,
    order_service: OrderService = Depends(get_order_service)
):
    """Cancel order (restores product stock - cross-app operation)"""
    try:
        order = order_service.cancel_order(order_id)
        return order
    except (ValidationError, NotFoundError) as e:
        status_code = status.HTTP_404_NOT_FOUND if isinstance(e, NotFoundError) else status.HTTP_400_BAD_REQUEST
        raise HTTPException(status_code=status_code, detail=str(e))
