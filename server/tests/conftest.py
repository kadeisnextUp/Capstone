import json

import pytest

# Every setting in D2 2.12. Cleared before each test so a developer's own
# environment can't change the results.
SETTING_NAMES = [
    "SUPABASE_URL",
    "SUPABASE_SECRET_KEY",
    "EXPO_ACCESS_TOKEN",
    "ALLOWED_ORIGINS",
    "ALLOWED_EMAIL_DOMAINS",
    "CAMPUS_TZ",
    "WALK_SPEED_MPS",
    "MARGIN_MINUTES",
    "FALLBACK_MINUTES",
    "MAX_UPLOAD_BYTES",
    "MAX_PDF_PAGES",
    "EXTRACTION_TIMEOUT_S",
    "WALK_RELOAD_HOURS",
    "NOTIFY_POLL_SECONDS",
    "NOTIFY_MAX_ATTEMPTS",
    "LOG_LEVEL",
]

TEST_SUPABASE_URL = "https://example-project.supabase.co"
TEST_SECRET_KEY = "sb_secret_test_only_0123456789"


@pytest.fixture(autouse=True)
def required_settings_only(monkeypatch):
    """Start each test with only the two required settings, and fresh caches."""
    from app.config import get_settings

    for name in SETTING_NAMES:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("SUPABASE_URL", TEST_SUPABASE_URL)
    monkeypatch.setenv("SUPABASE_SECRET_KEY", TEST_SECRET_KEY)
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


@pytest.fixture
def read_log_lines(capsys):
    """Return a function that parses everything written to stdout as JSON lines."""

    def read() -> list[dict]:
        out = capsys.readouterr().out
        return [json.loads(line) for line in out.splitlines() if line.strip()]

    return read
