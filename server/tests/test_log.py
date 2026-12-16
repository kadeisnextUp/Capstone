"""G4 Logging: log_event() (D2 2.13; EC-61, EC-63, EC-64)."""

import json
import sys
from datetime import datetime
from decimal import Decimal

import pytest

from app.log import configure_logging, log_event


@pytest.fixture(autouse=True)
def reset_log_level():
    yield
    configure_logging("INFO")


def test_each_event_is_one_json_line_with_time_level_and_fields(read_log_lines):
    log_event(
        "request",
        request_id="r-1",
        method="GET",
        route="/v1/categories",
        status=200,
        duration_ms=12,
    )

    [line] = read_log_lines()
    assert line["event"] == "request"
    assert line["level"] == "info"
    assert line["request_id"] == "r-1"
    assert line["method"] == "GET"
    assert line["route"] == "/v1/categories"
    assert line["status"] == 200
    assert line["duration_ms"] == 12
    assert datetime.fromisoformat(line["ts"]).utcoffset() is not None


def test_fields_off_the_allow_list_are_redacted(capsys):
    log_event(
        "request",
        request_id="r-1",
        course_name="CS 5001 Senior Design",
        building="Rhodes Hall",
        email="student@mail.uc.edu",
        push_token="ExponentPushToken[abc123]",
        pdf_text="MWF 10:10 AM - 11:05 AM",
    )

    out = capsys.readouterr().out
    for private in [
        "CS 5001",
        "Rhodes Hall",
        "student@mail.uc.edu",
        "ExponentPushToken",
        "10:10",
    ]:
        assert private not in out
    line = json.loads(out)
    assert line["course_name"] == "[redacted]"
    assert line["email"] == "[redacted]"
    assert line["request_id"] == "r-1"


def test_each_field_is_cut_to_500_characters(read_log_lines):
    log_event("request", stack="x" * 600)

    [line] = read_log_lines()
    assert line["stack"] == "x" * 500


def test_a_line_is_never_longer_than_8_kb(capsys):
    # Each emoji is written as a 12-character escape, so 500 of them is 6,000
    # bytes, and two such fields overflow 8 KB.
    log_event("request", request_id="r-1", route="😀" * 500, stack="😀" * 500)

    out = capsys.readouterr().out
    assert out.endswith("\n")
    assert len(out.rstrip("\n").encode("utf-8")) <= 8192
    line = json.loads(out)
    assert line["event"] == "request"
    assert line["request_id"] == "r-1"


def test_lines_below_the_configured_level_are_dropped(read_log_lines):
    configure_logging("WARNING")

    log_event("walk_table_loaded", level="info")
    log_event("config_invalid", level="error", setting="MARGIN_MINUTES")

    assert [line["event"] for line in read_log_lines()] == ["config_invalid"]


def test_an_unknown_level_is_written_as_info(read_log_lines):
    log_event("request", level="loud")

    [line] = read_log_lines()
    assert line["level"] == "info"


def test_values_json_cannot_encode_are_written_as_text(read_log_lines):
    log_event("request", duration_ms=Decimal("1.5"))

    [line] = read_log_lines()
    assert line["duration_ms"] == "1.5"


class BrokenOutput:
    def write(self, text):
        raise OSError("output closed")

    def flush(self):
        raise OSError("output closed")


def test_logging_never_raises_when_output_is_broken(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdout", BrokenOutput())

    log_event("request", request_id="r-1")

    assert capsys.readouterr().err == ""
