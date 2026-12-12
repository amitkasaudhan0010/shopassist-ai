import logging
from uuid import uuid4

from fastapi import APIRouter, HTTPException
from groq import (
    APIConnectionError,
    APIStatusError,
    RateLimitError,
)

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import generate_chat_response

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        answer = await generate_chat_response(request.message)

        return ChatResponse(
            conversation_id=request.conversation_id or uuid4(),
            message=request.message,
            answer=answer,
            response=answer,
            status="success"
        )

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI service rate limit reached. Please try again later.",
        )

    except APIConnectionError:
        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable.",
        )

    except APIStatusError:
        raise HTTPException(
            status_code=502,
            detail="AI service returned an error.",
        )
