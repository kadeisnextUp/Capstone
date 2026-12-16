"""G3 Configuration (D2 2.12).

Settings come from environment variables on the host; the defaults below live in
code. Secrets live only on the host, never in the repository. load_settings()
checks every type and range and raises ConfigError naming each bad setting,
never its value. get_settings() reads once and keeps the values until the host
restarts the server (EC-58).
"""

from functools import lru_cache
from typing import Annotated, Literal
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from pydantic import Field, SecretStr, ValidationError, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

CommaList = Annotated[list[str], NoDecode]


class ConfigError(Exception):
    """One or more settings are missing or out of range. Holds names only."""

    def __init__(self, settings: list[str]):
        self.settings = settings
        super().__init__("Missing or invalid settings: " + ", ".join(settings))


class Settings(BaseSettings):
    model_config = SettingsConfigDict(case_sensitive=False, frozen=True)

    supabase_url: str
    supabase_secret_key: SecretStr
    expo_access_token: SecretStr = SecretStr("")
    # D2 lists ALLOWED_ORIGINS as required, but A2 is a stretch goal (T25), so
    # there is no web app address yet. Empty means no browser origin is allowed.
    allowed_origins: CommaList = []
    allowed_email_domains: CommaList = ["mail.uc.edu", "uc.edu"]
    campus_tz: ZoneInfo = ZoneInfo("America/New_York")
    walk_speed_mps: float = Field(1.2, ge=0.8, le=2.0)
    margin_minutes: int = Field(5, ge=0, le=30)
    fallback_minutes: int = Field(15, ge=5, le=60)
    # Fixed by AC-01.6, so the only valid value is the default.
    max_upload_bytes: int = Field(10_485_760, ge=10_485_760, le=10_485_760)
    max_pdf_pages: int = Field(5, ge=1, le=20)
    extraction_timeout_s: float = Field(8, ge=1, le=9)
    walk_reload_hours: int = Field(6, ge=1, le=48)
    notify_poll_seconds: int = Field(10, ge=2, le=30)
    notify_max_attempts: int = Field(6, ge=1, le=10)
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    @field_validator("supabase_url")
    @classmethod
    def _https_url(cls, value: str) -> str:
        parts = urlsplit(value.strip())
        if parts.scheme != "https" or not parts.hostname:
            raise ValueError("must be an https URL")
        return value.strip()

    @field_validator("supabase_secret_key")
    @classmethod
    def _not_blank(cls, value: SecretStr) -> SecretStr:
        if not value.get_secret_value().strip():
            raise ValueError("must not be empty")
        return value

    @field_validator("allowed_origins", mode="before")
    @classmethod
    def _origins(cls, value: str | list[str]) -> list[str]:
        origins = [o.strip().rstrip("/") for o in _split(value) if o.strip()]
        for origin in origins:
            parts = urlsplit(origin)
            if parts.scheme not in ("http", "https") or not parts.hostname:
                raise ValueError("each origin must be an http or https URL")
        return origins

    @field_validator("allowed_email_domains", mode="before")
    @classmethod
    def _domains(cls, value: str | list[str]) -> list[str]:
        domains = [d.strip().lower() for d in _split(value) if d.strip()]
        if not domains:
            raise ValueError("must list at least one domain")
        return domains

    @field_validator("log_level", mode="before")
    @classmethod
    def _upper(cls, value: str) -> str:
        return value.upper() if isinstance(value, str) else value


def _split(value: str | list[str]) -> list[str]:
    return value.split(",") if isinstance(value, str) else value


def load_settings() -> Settings:
    """Read and check every setting. Raises ConfigError naming the bad ones."""
    try:
        return Settings()
    except ValidationError as exc:
        names = list(dict.fromkeys(str(err["loc"][0]).upper() for err in exc.errors()))
        # "from None" drops the ValidationError, whose text includes the bad value.
        raise ConfigError(names) from None


@lru_cache
def get_settings() -> Settings:
    """The settings loaded at startup, kept until the server restarts."""
    return load_settings()
