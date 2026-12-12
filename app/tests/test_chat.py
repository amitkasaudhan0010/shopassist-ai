from fastapi.testclient import TestClient

from app.main import app
from app.api.v1.routes import chat

client = TestClient(app)


def test_chat_returns_ai_response(monkeypatch):
    async def mock_generate_response(message: str):
        return "You can track your order using your tracking link."

    monkeypatch.setattr(
        chat,
        "generate_chat_response",
        mock_generate_response,
    )

    response = client.post(
        "/api/v1/chat",
        json={"message": "Where is my order?"},
    )

    assert response.status_code == 200
    assert "track your order" in response.json()["response"]