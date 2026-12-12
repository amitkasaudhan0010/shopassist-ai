
from uuid import uuid4

from app.schemas.chat import ChatRequest, ChatResponse


def process_customer_message(
    request: ChatRequest
) -> ChatResponse:

    conversation_id = (
        request.conversation_id or uuid4()
    )

    # Temporary response for our first backend version.
    # Later, we will replace this with LangGraph.

    answer = (
        f"Hello! Thank you for contacting ShopAssist AI. "
        f"You asked: {request.message}. "
        f"Our support assistant will help you."
    )

    return ChatResponse(
        conversation_id=conversation_id,
        message=request.message,
        answer=answer,
        status="success"
    )
