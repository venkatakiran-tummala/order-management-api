from fastapi import APIRouter, HTTPException, Query

from app.schemas.order_schema import CreateOrderRequest, OrderResponse, UpdateOrderStatusRequest
from app.services.order_service import (
    create_order,
    get_order,
    get_order_history,
    get_order_history_fast,
    update_order_status,
)

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("", response_model=OrderResponse)
def create_new_order(request: CreateOrderRequest):
    return create_order(request)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_by_id(order_id: int):
    order = get_order(order_id)

    # TASK 2 BUG: this should return HTTP 404, not 500.
    if order is None:
        raise Exception("Order lookup failed")

    return order


@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_status(order_id: int, request: UpdateOrderStatusRequest):
    # TASK 4 TODO: connect route to service logic and validate missing orders.
    updated_order = update_order_status(order_id, request.status)

    if updated_order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return updated_order


@router.get("", response_model=list[OrderResponse])
def list_orders(
    page: int | None = Query(default=None),
    pageSize: int | None = Query(default=None),
):
    # TASK 5 TODO: support pagination parameters correctly.
    return get_order_history(page=page, page_size=pageSize)


@router.get("/history/search", response_model=list[OrderResponse])
def search_order_history(customerEmail: str | None = None):
    return get_order_history_fast(customerEmail)
