
def test_create_customer(client):

    payload = {
        "name": "Rahul Sharma",
        "email": "rahul@example.com"
    }

    response = client.post(
        "/api/v1/customers",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Rahul Sharma"
    assert data["email"] == "rahul@example.com"
    assert "id" in data


def test_list_customers(client):

    response = client.get(
        "/api/v1/customers"
    )

    assert response.status_code == 200
    assert response.json() == []


def test_duplicate_customer_email(client):

    payload = {
        "name": "Rahul Sharma",
        "email": "rahul@example.com"
    }

    first = client.post(
        "/api/v1/customers",
        json=payload
    )

    second = client.post(
        "/api/v1/customers",
        json=payload
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_invalid_customer_email(client):

    payload = {
        "name": "Rahul Sharma",
        "email": "not-an-email"
    }

    response = client.post(
        "/api/v1/customers",
        json=payload
    )

    assert response.status_code == 422
