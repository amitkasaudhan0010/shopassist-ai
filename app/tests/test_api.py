from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["application"] == "ShopAssist AI"


def test_health_endpoint():
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_chat_endpoint(monkeypatch):
    async def mock_generate_chat_response(message: str) -> str:
        return f"Mocked answer for: {message}"

    monkeypatch.setattr(
        "app.api.v1.routes.chat.generate_chat_response",
        mock_generate_chat_response
    )

    payload = {
        "customer_id": "550e8400-e29b-41d4-a716-446655440000",
        "message": "Where is my order?",
        "language": "English"
    }

    response = client.post(
        "/api/v1/chat",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["message"] == "Where is my order?"
    assert data["answer"] == "Mocked answer for: Where is my order?"
    assert "conversation_id" in data


def test_chat_rejects_empty_message():
    payload = {
        "customer_id": "550e8400-e29b-41d4-a716-446655440000",
        "message": "",
        "language": "English"
    }

    response = client.post(
        "/api/v1/chat",
        json=payload
    )

    assert response.status_code == 422
