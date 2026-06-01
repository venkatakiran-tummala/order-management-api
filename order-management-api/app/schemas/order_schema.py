from pydantic import BaseModel, Field


class CreateOrderRequest(BaseModel):
    customerName: str
    customerEmail: str
    productId: int
    # TASK 1 BUG: quantity should reject 0 and negative numbers.
    # Current code allows invalid quantity values.
    quantity: int


class UpdateOrderStatusRequest(BaseModel):
    # TASK 4 TODO: validate allowed statuses.
    # Allowed: pending, confirmed, shipped, delivered, cancelled
    status: str


class OrderResponse(BaseModel):
    id: int
    customerName: str
    customerEmail: str
    productId: int
    quantity: int
    status: str
