"""Campus Companion API server: C1 to C7 and G1 to G4 (Technical Specification 2).

Run with: uvicorn app.main:create_app --factory --no-access-log
G4 writes its own line per request, so uvicorn's access log stays off.
"""

from fastapi import FastAPI

from app.config import ConfigError, get_settings
from app.errors import install_error_handlers
from app.log import RequestLogMiddleware, configure_logging, log_event


def create_app() -> FastAPI:
    """Build the app. Exits with code 1 if any setting is missing or out of range (G3)."""
    try:
        settings = get_settings()
    except ConfigError as exc:
        for name in exc.settings:
            log_event("config_invalid", level="error", setting=name)
        raise SystemExit(1) from None

    configure_logging(settings.log_level)
    app = FastAPI(title="Campus Companion API", version="0.1.0")
    install_error_handlers(app)
    app.add_middleware(RequestLogMiddleware)
    return app
