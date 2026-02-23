from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .enums import BookStatus


class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_length=1, max_length=200)

    # Strict int: rejects "2020" (string). Keeps API validation robust.
    published_year: int = Field(..., ge=0, le=2100, strict=True)

    genre: str = Field(..., min_length=1, max_length=100)
    status: BookStatus = Field(default=BookStatus.WISHLIST)

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=200)
    published_year: int | None = Field(default=None, ge=0, le=2100, strict=True)
    genre: str | None = Field(default=None, min_length=1, max_length=100)
    status: BookStatus | None = Field(default=None)

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    @model_validator(mode="after")
    def require_at_least_one_field(self) -> "BookUpdate":
        if not any(
            getattr(self, field) is not None
            for field in ("title", "author", "published_year", "genre", "status")
        ):
            raise ValueError("At least one field must be provided for update.")
        return self


class BookOut(BaseModel):
    id: int
    title: str
    author: str
    published_year: int
    genre: str
    status: BookStatus

    # Pydantic v2: use from_attributes=True to serialize ORM objects cleanly. :contentReference[oaicite:5]{index=5}
    model_config = ConfigDict(from_attributes=True)