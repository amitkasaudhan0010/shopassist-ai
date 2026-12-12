from uuid import UUID, uuid4
from fastapi.testclient import TestClient
from app.main import app
from app.api.v1.routes import conversations

client = TestClient(app)


def test_conversation_chat_new_session(monkeypatch):
    async def mock_generate_chat_response(history):
        return "Hello! How can I help you today?"

    monkeypatch.setattr(
        conversations,
        "generate_chat_response",
        mock_generate_chat_response
    )

    customer_id = str(uuid4())
    headers = {"X-Customer-ID": customer_id}
    payload = {"message": "Hello shop!"}

    response = client.post(
        "/api/v1/conversations/chat",
        json=payload,
        headers=headers
    )

    assert response.status_code == 200
    data = response.json()
    assert "session_id" in data
    assert data["response"] == "Hello! How can I help you today?"


def test_conversation_chat_specific_session(monkeypatch):
    async def mock_generate_chat_response(history):
        return "Response for specific session."

    monkeypatch.setattr(
        conversations,
        "generate_chat_response",
        mock_generate_chat_response
    )

    customer_id = str(uuid4())
    headers = {"X-Customer-ID": customer_id}

    # First create a session
    res1 = client.post(
        "/api/v1/conversations/chat",
        json={"message": "Init"},
        headers=headers
    )
    assert res1.status_code == 200
    session_id = res1.json()["session_id"]

    # Now chat with that session
    res2 = client.post(
        "/api/v1/conversations/chat",
        json={"message": "Follow up", "session_id": session_id},
        headers=headers
    )
    assert res2.status_code == 200
    assert res2.json()["session_id"] == session_id
