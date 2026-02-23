from __future__ import annotations

from typing import Sequence

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Book
from .schemas import BookCreate, BookUpdate


async def create_book(session: AsyncSession, payload: BookCreate) -> Book:
    book = Book(**payload.model_dump())
    session.add(book)
    await session.commit()
    await session.refresh(book)
    return book


async def get_book(session: AsyncSession, book_id: int) -> Book | None:
    return await session.get(Book, book_id)


async def list_books(session: AsyncSession, *, offset: int, limit: int) -> Sequence[Book]:
    stmt = select(Book).offset(offset).limit(limit).order_by(Book.id.asc())
    result = await session.execute(stmt)
    return result.scalars().all()


async def search_books(
    session: AsyncSession,
    *,
    author: str | None,
    genre: str | None,
) -> Sequence[Book]:
    stmt: Select[tuple[Book]] = select(Book)

    # Case-insensitive "contains" filtering for SQLite via lower().
    if author:
        stmt = stmt.where(func.lower(Book.author).contains(author.lower()))
    if genre:
        stmt = stmt.where(func.lower(Book.genre).contains(genre.lower()))

    stmt = stmt.order_by(Book.id.asc())

    result = await session.execute(stmt)
    return result.scalars().all()


async def update_book(session: AsyncSession, *, book: Book, payload: BookUpdate) -> Book:
    updates = payload.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(book, key, value)

    session.add(book)
    await session.commit()
    await session.refresh(book)
    return book


async def delete_book(session: AsyncSession, *, book: Book) -> None:
    await session.delete(book)
    await session.commit()