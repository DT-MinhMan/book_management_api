from __future__ import annotations

from sqlalchemy import Enum as SAEnum
from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from .enums import BookStatus


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(200), nullable=False, index=True)

    published_year: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    genre: Mapped[str] = mapped_column(String(100), nullable=False, index=True)

    status: Mapped[BookStatus] = mapped_column(
        SAEnum(
            BookStatus,
            name="book_status",
            native_enum=False,
            create_constraint=True,
            # By default SQLAlchemy persists Enum *names*; values_callable persists Enum.value instead. :contentReference[oaicite:4]{index=4}
            values_callable=lambda enum_cls: [e.value for e in enum_cls],
        ),
        nullable=False,
        default=BookStatus.WISHLIST,
        index=True,
    )