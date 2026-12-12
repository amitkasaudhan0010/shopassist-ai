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


async def generate_chat_response(message: str) -> str:
    try:
        completion = await groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SHOPASSIST_SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": message,
                },
            ],
            temperature=0.3,
            max_tokens=500,
        )

        answer = completion.choices[0].message.content

        if not answer:
            raise RuntimeError("The model returned an empty response")

        return answer.strip()

    except RateLimitError:
        logger.warning("Groq rate limit reached")
        raise

    except APIConnectionError:
        logger.exception("Could not connect to Groq")
        raise

    except APIStatusError:
        logger.exception("Groq returned an API error")
        raise