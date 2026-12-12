from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from groq import RateLimitError, APIConnectionError, APIStatusError

from app.database import get_db
from app.schemas.conversation import (
    ConversationChatRequest,
    ConversationChatResponse,
)
from app.services.conversation_service import (
    create_session,
    get_customer_session,
    get_recent_messages,
    save_message,
)
from app.services.chat_service import generate_chat_response
from app.schemas.conversation import (
    ChatHistoryResponse,
    ChatMessageRead,
)
from app.services.conversation_service import get_all_messages

router = APIRouter()


@router.post(
    "/conversations/chat",
    response_model=ConversationChatResponse,
)
async def conversation_chat(
    request: ConversationChatRequest,
    customer_id: UUID = Header(alias="X-Customer-ID"),
    db: Session = Depends(get_db),
):
    # Create a new conversation or verify ownership of an existing one.
    if request.session_id:
        session = get_customer_session(
            db,
            request.session_id,
            customer_id,
        )

        if not session:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found",
            )
    else:
        session = create_session(db, customer_id)

    # Save the customer's new message.
    save_message(
        db,
        session.id,
        "user",
        request.message,
    )

    # Load recent history, including the message just saved.
    history = get_recent_messages(
        db,
        session.id,
        limit=20,
    )

    messages = [
        {"role": item.role, "content": item.content}
        for item in history
    ]

    try:
        answer = await generate_chat_response(messages)

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI service rate limit reached",
        )

    except APIConnectionError:
        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable",
        )

    except APIStatusError:
        raise HTTPException(
            status_code=502,
            detail="AI service returned an error",
        )

    # Save the assistant's response.
    save_message(
        db,
        session.id,
        "assistant",
        answer,
    )

    return ConversationChatResponse(
        session_id=session.id,
        response=answer,
    )
@router.get(
    "/conversations/{session_id}",
    response_model=ChatHistoryResponse,
)
def get_conversation_history(
    session_id: UUID,
    customer_id: UUID = Header(alias="X-Customer-ID"),
    db: Session = Depends(get_db),
):
    session = get_customer_session(
        db,
        session_id,
        customer_id,
    )

    if not session:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found",
        )

    messages = get_all_messages(db, session_id)

    return ChatHistoryResponse(
        session_id=session.id,
        messages=[
            ChatMessageRead.model_validate(message)
            for message in messages
        ],
    )