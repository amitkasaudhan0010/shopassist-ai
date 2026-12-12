
import uuid

from sqlalchemy import String, Numeric, Boolean, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Product(Base):

    __tablename__ = "products"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True
    )

    price: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    is_available: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="product"
    )
