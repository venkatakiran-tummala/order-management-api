def create_order(client, index):
    return client.post(
        "/orders",
        json={
            "customerName": f"User {index}",
            "customerEmail": f"user{index}@example.com",
            "productId": 500 + index,
            "quantity": 1,
        },
    )


def test_order_history_supports_pagination(client):
    for index in range(1, 6):
        create_order(client, index)

    response = client.get("/orders?page=2&pageSize=2")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["id"] == 3
    assert data[1]["id"] == 4


def test_invalid_pagination_values_are_rejected(client):
    response = client.get("/orders?page=0&pageSize=2")

    assert response.status_code in (400, 422)
