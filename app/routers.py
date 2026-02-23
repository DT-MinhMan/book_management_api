from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from . import crud
from .db import get_session
from .exceptions import BookNotFoundError
from .schemas import BookCreate, BookOut, BookUpdate

router = APIRouter(prefix="/books", tags=["books"])


@router.post("", response_model=BookOut, status_code=status.HTTP_201_CREATED)
async def create_book(
    payload: BookCreate,
    session: AsyncSession = Depends(get_session),
) -> BookOut:
    book = await crud.create_book(session, payload)
    return book


@router.get("", response_model=list[BookOut])
async def list_books(
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_session),
) -> list[BookOut]:
    books = await crud.list_books(session, offset=offset, limit=limit)
    return list(books)


@router.get("/search", response_model=list[BookOut])
async def search_books(
    author: str | None = Query(default=None, min_length=1),
    genre: str | None = Query(default=None, min_length=1),
    session: AsyncSession = Depends(get_session),
) -> list[BookOut]:
    if not author and not genre:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Provide at least one filter: author or genre.",
        )

    books = await crud.search_books(session, author=author, genre=genre)
    return list(books)


@router.get("/{book_id}", response_model=BookOut)
async def get_book(
    book_id: int,
    session: AsyncSession = Depends(get_session),
) -> BookOut:
    book = await crud.get_book(session, book_id)
    if not book:
        raise BookNotFoundError(book_id)
    return book


@router.patch("/{book_id}", response_model=BookOut)
async def update_book(
    book_id: int,
    payload: BookUpdate,
    session: AsyncSession = Depends(get_session),
) -> BookOut:
    book = await crud.get_book(session, book_id)
    if not book:
        raise BookNotFoundError(book_id)

    updated = await crud.update_book(session, book=book, payload=payload)
    return updated


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: int,
    session: AsyncSession = Depends(get_session),
) -> None:
    book = await crud.get_book(session, book_id)
    if not book:
        raise BookNotFoundError(book_id)

    await crud.delete_book(session, book=book)
    return None