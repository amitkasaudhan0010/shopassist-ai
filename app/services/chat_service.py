import logging

from groq import (
    APIConnectionError,
    APIStatusError,
    RateLimitError,
)

from app.core.llm import groq_client
from app.core.config import GROQ_MODEL
from app.core.prompts import SHOPASSIST_SYSTEM_PROMPT

logger = logging.getLogger(__name__)


from app.core.llm import groq_client
from app.core.config import GROQ_MODEL
from app.core.prompts import SHOPASSIST_SYSTEM_PROMPT


async def generate_chat_response(
    history: list[dict[str, str]],
) -> str:

    messages = [
        {
            "role": "system",
            "content": SHOPASSIST_SYSTEM_PROMPT,
        },
        *history,
    ]

    completion = await groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.3,
        max_tokens=500,
    )

    answer = completion.choices[0].message.content

    if not answer:
        raise RuntimeError("The model returned an empty response")

    return answer.strip()