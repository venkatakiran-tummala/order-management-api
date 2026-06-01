def test_missing_order_returns_404(client):
    response = client.get("/orders/999")

    assert response.status_code == 404
    assert "not found" in response.text.lower()


def test_existing_order_lookup_still_works(client):
    create_response = client.post(
        "/orders",
        json={
            "customerName": "Mounika",
            "customerEmail": "mounika@example.com",
            "productId": 201,
            "quantity": 1,
        },
    )

    order_id = create_response.json()["id"]
    response = client.get(f"/orders/{order_id}")

    assert response.status_code == 200
    assert response.json()["id"] == order_id
