from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from .db import close_db, init_db
from .exceptions import AppError, NotFoundError
from .routers import router as books_router

logger = logging.getLogger("book_api")

tags_metadata = [
    {
        "name": "health",
        "description": "Health and readiness endpoints.",
    },
    {
        "name": "books",
        "description": "CRUD operations and search for books.",
    },
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db()


app = FastAPI(
    title="Book Management API",
    version="1.0.0",
    lifespan=lifespan,  # Modern startup/shutdown resource handling :contentReference[oaicite:6]{index=6}
    openapi_tags=tags_metadata,  # Organized Swagger tags :contentReference[oaicite:7]{index=7}
)

app.include_router(books_router)


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}


def _error_payload(
    *,
    error_type: str,
    message: str,
    details: Any | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {"error": {"type": error_type, "message": message}}
    if details is not None:
        payload["error"]["details"] = details
    return payload


@app.exception_handler(NotFoundError)
async def not_found_error_handler(request: Request, exc: NotFoundError) -> JSONResponse:
    return JSONResponse(
        status_code=404,
        content=_error_payload(
            error_type="not_found",
            message=exc.message,
            details=exc.details,
        ),
    )


@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content=_error_payload(
            error_type="app_error",
            message=exc.message,
            details=exc.details,
        ),
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    # Keep only stable/JSON-safe parts of Pydantic errors.
    # FastAPI supports global exception handlers like this. :contentReference[oaicite:8]{index=8}
    cleaned = []
    for err in exc.errors():
        err.pop("input", None)  # avoid non-serializable payloads
        cleaned.append(err)

    return JSONResponse(
        status_code=422,
        content=_error_payload(
            error_type="validation_error",
            message="Request validation failed.",
            details={"errors": cleaned, "path": request.url.path},
        ),
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(
    request: Request,
    exc: StarletteHTTPException,
) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content=_error_payload(
            error_type="http_error",
            message=str(exc.detail),
            details={"path": request.url.path},
        ),
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content=_error_payload(
            error_type="internal_server_error",
            message="Something went wrong.",
        ),
    )