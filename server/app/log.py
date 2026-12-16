"""G4 Logging (D2 2.13).

One JSON object per line on standard output. Only allow-listed fields are
written; anything else, such as a course name, building, email, push token, or
PDF text, becomes "[redacted]" (EC-63). Each field is cut to 500 characters and
each line to 8 KB (EC-61). Logging never raises an error into the caller (EC-64).

RequestLogMiddleware gives every request an ID, returns it in the X-Request-ID
header, and writes one "request" line when the request ends.
"""

import json
import logging
import sys
import time
import traceback
import uuid
from datetime import UTC, datetime
from pathlib import PurePath
from typing import Any

from starlette.datastructures import MutableHeaders
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.errors import error_response

# Add a field here only after checking it can never hold personal data (NFR-02).
ALLOWED_FIELDS = frozenset(
    {
        "request_id",
        "method",
        "route",
        "status",
        "duration_ms",
        "user_id",
        "error_type",
        "stack",
        "setting",
    }
)
REDACTED = "[redacted]"
CUT = "[cut]"
MAX_FIELD_CHARS = 500
MAX_LINE_BYTES = 8192

_LEVELS = {
    "debug": logging.DEBUG,
    "info": logging.INFO,
    "warning": logging.WARNING,
    "error": logging.ERROR,
}


class _StdoutHandler(logging.Handler):
    """Writes each line to whatever standard output is at the time of writing.

    Failures propagate to log_event(), which swallows them (EC-64).
    """

    def emit(self, record: logging.LogRecord) -> None:
        sys.stdout.write(record.getMessage() + "\n")
        sys.stdout.flush()


_logger = logging.getLogger("campus_companion")
_logger.propagate = False
_logger.setLevel(logging.INFO)
_logger.addHandler(_StdoutHandler())


def configure_logging(level: str) -> None:
    """Drop lines below this level (G3 LOG_LEVEL)."""
    _logger.setLevel(_LEVELS.get(level.lower(), logging.INFO))


def log_event(name: str, level: str = "info", **fields: Any) -> None:
    """Write one log line. Never raises."""
    try:
        level = level.lower() if level.lower() in _LEVELS else "info"
        levelno = _LEVELS[level]
        if not _logger.isEnabledFor(levelno):
            return
        line: dict[str, Any] = {
            "ts": datetime.now(UTC).isoformat(timespec="milliseconds"),
            "level": level,
            "event": _cut(name),
        }
        for key, value in fields.items():
            line[key] = _cut(value) if key in ALLOWED_FIELDS else REDACTED
        _logger.log(levelno, _fit(line))
    except Exception:
        pass


def _cut(value: Any) -> Any:
    if value is None or isinstance(value, bool | int | float):
        return value
    return str(value)[:MAX_FIELD_CHARS]


def _fit(line: dict[str, Any]) -> str:
    """Encode the line, replacing the longest fields with "[cut]" until it fits in 8 KB."""
    text = json.dumps(line)
    fixed = {"ts", "level", "event"}
    while len(text.encode("utf-8")) > MAX_LINE_BYTES:
        longest = max(
            (key for key in line if key not in fixed and line[key] != CUT),
            key=lambda key: len(json.dumps(line[key])),
            default=None,
        )
        if longest is None:
            break
        line[longest] = CUT
        text = json.dumps(line)
    return text


class RequestLogMiddleware:
    """One request ID and one log line per HTTP request (D2 2.13 steps 1 and 2).

    An unexpected exception becomes a 500 internal_error body here, and only its
    type and stack frames are logged, never its message, which could hold
    request data.
    """

    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request_id = str(uuid.uuid4())
        state = scope.setdefault("state", {})
        state["request_id"] = request_id
        started = time.perf_counter()
        status = 500
        response_started = False
        error: Exception | None = None

        async def send_with_id(message: Message) -> None:
            nonlocal status, response_started
            if message["type"] == "http.response.start":
                status = message["status"]
                response_started = True
                MutableHeaders(scope=message).append("X-Request-ID", request_id)
            await send(message)

        try:
            await self.app(scope, receive, send_with_id)
        except Exception as exc:
            error = exc
            if response_started:
                raise
            response = error_response(
                request_id, 500, "internal_error", "Something went wrong. Please try again."
            )
            await response(scope, receive, send_with_id)
        finally:
            route = scope.get("route")
            fields: dict[str, Any] = {
                "request_id": request_id,
                "method": scope["method"],
                "route": getattr(route, "path", None),
                "status": status,
                "duration_ms": round((time.perf_counter() - started) * 1000),
                "user_id": state.get("user_id"),
            }
            if error is not None:
                fields["error_type"] = type(error).__name__
                fields["stack"] = _stack(error)
            log_event("request", level="error" if error else "info", **fields)


def _stack(exc: BaseException) -> str:
    """Frames only, innermost first, so the 500-character cut keeps the most useful ones."""
    frames = traceback.extract_tb(exc.__traceback__)
    return " < ".join(
        f"{'/'.join(PurePath(f.filename).parts[-2:])}:{f.lineno} in {f.name}"
        for f in reversed(frames)
    )
