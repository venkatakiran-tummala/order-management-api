def test_order_history_filter_remains_correct(client):
    for index in range(1, 11):
        client.post(
            "/orders",
            json={
                "customerName": f"User {index}",
                "customerEmail": "target@example.com" if index % 2 == 0 else "other@example.com",
                "productId": 600 + index,
                "quantity": 1,
            },
        )

    response = client.get("/orders/history/search?customerEmail=target@example.com")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 5
    assert all(order["customerEmail"] == "target@example.com" for order in data)
