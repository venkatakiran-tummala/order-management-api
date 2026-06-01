from typing import Any


orders: list[dict[str, Any]] = []
next_order_id = 1


def reset_orders():
    global orders, next_order_id
    orders = []
    next_order_id = 1


def create_order(order_data):
    global next_order_id

    order = {
        "id": next_order_id,
        "customerName": order_data.customerName,
        "customerEmail": order_data.customerEmail,
        "productId": order_data.productId,
        "quantity": order_data.quantity,
        "status": "pending",
    }

    next_order_id += 1
    orders.append(order)
    return order


def get_order(order_id: int):
    for order in orders:
        if order["id"] == order_id:
            return order

    # TASK 2 BUG: route currently turns this into a generic server error.
    return None


def update_order_status(order_id: int, status: str):
    # TASK 4 TODO: implement status update logic.
    # Should return updated order, or None if missing.
    return None


def get_order_history(page: int | None = None, page_size: int | None = None):
    # TASK 5 TODO: add pagination.
    # Current implementation returns all orders at once.
    return orders


def get_order_history_fast(customer_email: str | None = None):
    # TASK 6 BUG: inefficient filtering behavior for large order lists.
    # Students can improve this logic while keeping the response correct.
    result = []

    for order in orders:
        if customer_email is None:
            result.append(order)
        else:
            if order["customerEmail"] == customer_email:
                result.append(order)

    return result
