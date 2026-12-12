from uuid import UUID

from pydantic import BaseModel, Field


class ConversationChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=5000)
    session_id: UUID | None = None


class ConversationChatResponse(BaseModel):
    session_id: UUID
    response: str


class ChatMessageRead(BaseModel):
    id: UUID
    role: str
    content: str

    model_config = {"from_attributes": True}


class ChatHistoryResponse(BaseModel):
    session_id: UUID
    messages: list[ChatMessageRead]