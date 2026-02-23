from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class AppError(Exception):
    message: str
    details: dict[str, Any] | None = None


@dataclass(frozen=True)
class NotFoundError(AppError):
    pass


@dataclass(frozen=True)
class BookNotFoundError(NotFoundError):
    book_id: int = 0

    def __init__(self, book_id: int) -> None:
        super().__init__(
            message=f"Book with id={book_id} was not found.",
            details={"book_id": book_id},
        )
        object.__setattr__(self, "book_id", book_id)