"""The error body every endpoint returns (Technical Specification 3.1).

{ "error": { "code": ..., "message": ..., "field": ..., "request_id": ... } }

`field` is empty when no field is at fault. G4 supplies `request_id`, which is
also sent in the X-Request-ID header.
"""

from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

_HTTP_CODES = {404: "not_found", 405: "method_not_allowed"}
_LOCATIONS = {"body", "query", "path", "header", "cookie"}


class ApiError(Exception):
    """Raise from any component to return a documented error code."""

    def __init__(self, status: int, code: str, message: str, field: str = ""):
        super().__init__(code)
        self.status = status
        self.code = code
        self.message = message
        self.field = field


def error_response(
    request_id: str,
    status: int,
    code: str,
    message: str,
    field: str = "",
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    body = {"code": code, "message": message, "field": field, "request_id": request_id}
    return JSONResponse({"error": body}, status_code=status, headers=headers)


def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApiError)
    async def _api_error(request: Request, exc: ApiError) -> JSONResponse:
        return error_response(_request_id(request), exc.status, exc.code, exc.message, exc.field)

    @app.exception_handler(RequestValidationError)
    async def _invalid(request: Request, exc: RequestValidationError) -> JSONResponse:
        first = exc.errors()[0]
        return error_response(
            _request_id(request), 422, "invalid_request", first["msg"], _field(first["loc"])
        )

    @app.exception_handler(HTTPException)
    async def _http(request: Request, exc: HTTPException) -> JSONResponse:
        code = _HTTP_CODES.get(exc.status_code, "invalid_request")
        return error_response(
            _request_id(request), exc.status_code, code, str(exc.detail), headers=exc.headers
        )


def _request_id(request: Request) -> str:
    return getattr(request.state, "request_id", "")


def _field(loc: tuple[Any, ...]) -> str:
    """("body", "courses", 2, "end_time") -> "courses[2].end_time"."""
    parts = list(loc)
    if parts and parts[0] in _LOCATIONS:
        parts = parts[1:]
    field = ""
    for part in parts:
        if isinstance(part, int):
            field += f"[{part}]"
        else:
            field += f".{part}" if field else str(part)
    return field
