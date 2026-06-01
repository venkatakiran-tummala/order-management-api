def test_invalid_customer_email_is_rejected(client):
    response = client.post(
        "/orders",
        json={
            "customerName": "Bad Email User",
            "customerEmail": "not-an-email",
            "productId": 301,
            "quantity": 1,
        },
    )

    assert response.status_code in (400, 422)


def test_valid_customer_email_is_accepted(client):
    response = client.post(
        "/orders",
        json={
            "customerName": "Good Email User",
            "customerEmail": "good@example.com",
            "productId": 302,
            "quantity": 1,
        },
    )

    assert response.status_code == 200
    assert response.json()["customerEmail"] == "good@example.com"
