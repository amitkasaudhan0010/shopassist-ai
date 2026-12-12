from groq import AsyncGroq

from app.core.config import GROQ_API_KEY

groq_client = AsyncGroq(
    api_key=GROQ_API_KEY
)