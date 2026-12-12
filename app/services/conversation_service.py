from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.chat import ChatSession, ChatMessage


def create_session(
    db: Session,
    customer_id: UUID,
) -> ChatSession:
    from app.models.customer import Customer

    customer = db.get(Customer, customer_id)
    if not customer:
        customer = Customer(
            id=customer_id,
            name=f"Customer {str(customer_id)[:8]}",
            email=f"customer_{customer_id.hex[:8]}@example.com"
        )
        db.add(customer)
        db.flush()

    session = ChatSession(customer_id=customer_id)

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def get_customer_session(
    db: Session,
    session_id: UUID,
    customer_id: UUID,
) -> ChatSession | None:
    statement = select(ChatSession).where(
        ChatSession.id == session_id,
        ChatSession.customer_id == customer_id,
    )

    return db.scalar(statement)


from datetime import datetime, timezone

def save_message(
    db: Session,
    session_id: UUID,
    role: str,
    content: str,
) -> ChatMessage:
    if role not in {"user", "assistant"}:
        raise ValueError("Invalid message role")

    session = db.get(ChatSession, session_id)

    if session is None:
        raise ValueError("Conversation does not exist")

    session.updated_at = datetime.now(timezone.utc)

    message = ChatMessage(
        session_id=session_id,
        role=role,
        content=content,
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


def get_recent_messages(
    db: Session,
    session_id: UUID,
    limit: int = 20,
) -> list[ChatMessage]:
    statement = (
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.desc())
        .limit(limit)
    )

    messages = list(db.scalars(statement).all())

    # Query newest first, then reverse to send chronological history.
    return list(reversed(messages))


def get_all_messages(
    db: Session,
    session_id: UUID,
) -> list[ChatMessage]:
    statement = (
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.asc())
    )

    return list(db.scalars(statement).all())
