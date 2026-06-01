def test_update_order_status(client):
    create_response = client.post(
        "/orders",
        json={
            "customerName": "Status User",
            "customerEmail": "status@example.com",
            "productId": 401,
            "quantity": 1,
        },
    )
    order_id = create_response.json()["id"]

    response = client.patch(f"/orders/{order_id}/status", json={"status": "confirmed"})

    assert response.status_code == 200
    assert response.json()["status"] == "confirmed"


def test_invalid_order_status_is_rejected(client):
    create_response = client.post(
        "/orders",
        json={
            "customerName": "Invalid Status User",
            "customerEmail": "invalid-status@example.com",
            "productId": 402,
            "quantity": 1,
        },
    )
    order_id = create_response.json()["id"]

    response = client.patch(f"/orders/{order_id}/status", json={"status": "unknown"})

    assert response.status_code in (400, 422)


def test_update_missing_order_returns_404(client):
    response = client.patch("/orders/999/status", json={"status": "confirmed"})

    assert response.status_code == 404
