
from fastapi import APIRouter, status

from app.schemas.chat import (
    ChatRequest,
    ChatResponse
)

from app.services.chat_service import (
    process_customer_message
)


router = APIRouter(
    prefix="/chat",
    tags=["Customer Support"]
)


@router.post(
    "",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK
)
def chat_with_support(
    request: ChatRequest
):
    response = process_customer_message(request)

    return response
