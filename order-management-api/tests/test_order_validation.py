def test_order_quantity_must_be_greater_than_zero(client):
    response = client.post(
        "/orders",
        json={
            "customerName": "Avinash",
            "customerEmail": "avinash@example.com",
            "productId": 101,
            "quantity": 0,
        },
    )

    assert response.status_code in (400, 422)


def test_valid_order_quantity_still_works(client):
    response = client.post(
        "/orders",
        json={
            "customerName": "Avinash",
            "customerEmail": "avinash@example.com",
            "productId": 101,
            "quantity": 2,
        },
    )

    assert response.status_code == 200
    assert response.json()["quantity"] == 2
