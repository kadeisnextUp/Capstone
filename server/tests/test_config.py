"""G3 Configuration (D2 2.12; EC-57, EC-58, EC-59)."""

import traceback
from zoneinfo import ZoneInfo

import pytest

from app.config import ConfigError, get_settings, load_settings
from tests.conftest import TEST_SECRET_KEY


def test_only_the_two_required_settings_are_needed():
    settings = load_settings()

    assert settings.supabase_url == "https://example-project.supabase.co"
    assert settings.allowed_email_domains == ["mail.uc.edu", "uc.edu"]
    assert settings.campus_tz == ZoneInfo("America/New_York")


@pytest.mark.parametrize("name", ["SUPABASE_URL", "SUPABASE_SECRET_KEY"])
def test_a_missing_required_setting_stops_loading_and_names_it(monkeypatch, name):
    monkeypatch.delenv(name)

    with pytest.raises(ConfigError) as exc:
        load_settings()

    assert exc.value.settings == [name]


@pytest.mark.parametrize(
    "name, value",
    [
        ("WALK_SPEED_MPS", "0.79"),
        ("WALK_SPEED_MPS", "2.01"),
        ("MARGIN_MINUTES", "-5"),
        ("MARGIN_MINUTES", "31"),
        ("MARGIN_MINUTES", "five"),
        ("FALLBACK_MINUTES", "4"),
        ("FALLBACK_MINUTES", "61"),
        ("MAX_UPLOAD_BYTES", "10485761"),
        ("MAX_UPLOAD_BYTES", "1048576"),
        ("MAX_PDF_PAGES", "0"),
        ("MAX_PDF_PAGES", "21"),
        ("EXTRACTION_TIMEOUT_S", "0.9"),
        ("EXTRACTION_TIMEOUT_S", "9.1"),
        ("WALK_RELOAD_HOURS", "0"),
        ("WALK_RELOAD_HOURS", "49"),
        ("NOTIFY_POLL_SECONDS", "1"),
        ("NOTIFY_POLL_SECONDS", "31"),
        ("NOTIFY_MAX_ATTEMPTS", "0"),
        ("NOTIFY_MAX_ATTEMPTS", "11"),
        ("SUPABASE_URL", "http://example-project.supabase.co"),
        ("SUPABASE_URL", "not a url"),
        ("SUPABASE_SECRET_KEY", ""),
        ("SUPABASE_SECRET_KEY", "   "),
        ("ALLOWED_EMAIL_DOMAINS", ""),
        ("ALLOWED_EMAIL_DOMAINS", " , "),
        ("ALLOWED_ORIGINS", "admin.example.edu"),
        ("CAMPUS_TZ", "Mars/Olympus_Mons"),
        ("LOG_LEVEL", "VERBOSE"),
    ],
)
def test_a_bad_value_stops_loading_and_names_the_setting(monkeypatch, name, value):
    monkeypatch.setenv(name, value)

    with pytest.raises(ConfigError) as exc:
        load_settings()

    assert exc.value.settings == [name]


@pytest.mark.parametrize(
    "name, value",
    [
        ("WALK_SPEED_MPS", "0.8"),
        ("WALK_SPEED_MPS", "2.0"),
        ("MARGIN_MINUTES", "0"),
        ("MARGIN_MINUTES", "30"),
        ("FALLBACK_MINUTES", "5"),
        ("FALLBACK_MINUTES", "60"),
        ("MAX_UPLOAD_BYTES", "10485760"),
        ("MAX_PDF_PAGES", "1"),
        ("MAX_PDF_PAGES", "20"),
        ("EXTRACTION_TIMEOUT_S", "1"),
        ("EXTRACTION_TIMEOUT_S", "9"),
        ("WALK_RELOAD_HOURS", "1"),
        ("WALK_RELOAD_HOURS", "48"),
        ("NOTIFY_POLL_SECONDS", "2"),
        ("NOTIFY_POLL_SECONDS", "30"),
        ("NOTIFY_MAX_ATTEMPTS", "1"),
        ("NOTIFY_MAX_ATTEMPTS", "10"),
    ],
)
def test_values_at_the_edges_of_each_range_are_accepted(monkeypatch, name, value):
    monkeypatch.setenv(name, value)

    load_settings()


def test_every_bad_setting_is_named_at_once(monkeypatch):
    monkeypatch.delenv("SUPABASE_URL")
    monkeypatch.setenv("MARGIN_MINUTES", "-5")

    with pytest.raises(ConfigError) as exc:
        load_settings()

    assert sorted(exc.value.settings) == ["MARGIN_MINUTES", "SUPABASE_URL"]


def test_the_error_and_its_traceback_never_show_the_bad_value(monkeypatch):
    monkeypatch.setenv("SUPABASE_URL", "http://leaked-host.example")

    with pytest.raises(ConfigError) as exc:
        load_settings()

    printed = "".join(traceback.format_exception(exc.value))
    assert "SUPABASE_URL" in printed
    assert "leaked-host" not in printed


def test_secrets_do_not_appear_when_settings_are_printed(monkeypatch):
    monkeypatch.setenv("EXPO_ACCESS_TOKEN", "expo_token_test_only")

    settings = load_settings()

    assert TEST_SECRET_KEY not in repr(settings)
    assert "expo_token_test_only" not in repr(settings)
    assert settings.supabase_secret_key.get_secret_value() == TEST_SECRET_KEY
    assert settings.expo_access_token.get_secret_value() == "expo_token_test_only"


def test_lists_are_comma_separated_and_normalized(monkeypatch):
    monkeypatch.setenv("ALLOWED_EMAIL_DOMAINS", " Mail.UC.edu ,uc.edu ")
    monkeypatch.setenv("ALLOWED_ORIGINS", "https://admin.example.edu/, http://localhost:5173")

    settings = load_settings()

    assert settings.allowed_email_domains == ["mail.uc.edu", "uc.edu"]
    assert settings.allowed_origins == ["https://admin.example.edu", "http://localhost:5173"]


def test_log_level_ignores_case(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "debug")

    assert load_settings().log_level == "DEBUG"


def test_settings_are_read_once_and_kept_until_restart(monkeypatch):
    get_settings()
    monkeypatch.setenv("MARGIN_MINUTES", "20")

    assert get_settings().margin_minutes == 5
