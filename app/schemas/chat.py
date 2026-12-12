from typing import Optional, Any
from uuid import UUID
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    conversation_id: Optional[UUID] = None
    customer_id: Optional[str] = None
    user_id: Optional[str] = None
    language: Optional[str] = "English"
    metadata: Optional[dict[str, Any]] = None


class ChatResponse(BaseModel):
    conversation_id: Optional[UUID] = None
    message: Optional[str] = None
    answer: str
    response: Optional[str] = None
    status: str = "success"
