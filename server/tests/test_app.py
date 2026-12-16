"""Server startup (G3), the request middleware (G4), and the error body (Tech Spec 3.1)."""

import json
import uuid

import pytest
from fastapi import Request
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

from app.errors import ApiError
from app.log import configure_logging
from app.main import create_app


@pytest.fixture(autouse=True)
def reset_log_level():
    yield
    configure_logging("INFO")


class Item(BaseModel):
    name: str = Field(min_length=1)


class ItemList(BaseModel):
    items: list[Item]


@pytest.fixture
def client():
    app = create_app()

    @app.get("/v1/things/{thing_id}")
    def get_thing(thing_id: int):
        return {"thing_id": thing_id}

    @app.get("/v1/whoami")
    def whoami(request: Request):
        request.state.user_id = "8a1f3c52-6b0e-4f7d-9d2a-1c3e5f7a9b0d"
        return {}

    @app.post("/v1/items")
    def post_items(body: ItemList):
        return {}

    @app.post("/v1/events/{event_id}/cancel")
    def cancel(event_id: int):
        raise ApiError(409, "already_cancelled", "This event was already cancelled.")

    @app.get("/v1/crash")
    def crash():
        raise RuntimeError("could not read CS 5001 Senior Design in Rhodes Hall")

    return TestClient(app)


def request_lines(lines: list[dict]) -> list[dict]:
    return [line for line in lines if line["event"] == "request"]


def test_the_server_refuses_to_start_with_bad_settings(monkeypatch, capsys, read_log_lines):
    monkeypatch.delenv("SUPABASE_SECRET_KEY")
    monkeypatch.setenv("SUPABASE_URL", "http://leaked-host.example")

    with pytest.raises(SystemExit) as exc:
        create_app()

    assert exc.value.code == 1
    lines = read_log_lines()
    assert sorted((line["event"], line["level"], line["setting"]) for line in lines) == [
        ("config_invalid", "error", "SUPABASE_SECRET_KEY"),
        ("config_invalid", "error", "SUPABASE_URL"),
    ]
    assert all("leaked-host" not in str(line) for line in lines)


def test_log_level_setting_is_applied_at_startup(monkeypatch, read_log_lines):
    monkeypatch.setenv("LOG_LEVEL", "ERROR")
    app = create_app()

    @app.get("/v1/ok")
    def ok():
        return {}

    TestClient(app).get("/v1/ok")

    assert request_lines(read_log_lines()) == []


def test_each_request_gets_an_id_and_one_log_line(client, read_log_lines):
    response = client.get("/v1/things/7")

    assert response.status_code == 200
    request_id = response.headers["X-Request-ID"]
    uuid.UUID(request_id)
    [line] = request_lines(read_log_lines())
    assert line["request_id"] == request_id
    assert line["method"] == "GET"
    assert line["route"] == "/v1/things/{thing_id}"
    assert line["status"] == 200
    assert isinstance(line["duration_ms"], int)
    assert line["duration_ms"] >= 0
    assert line["user_id"] is None


def test_each_request_gets_a_new_id(client):
    first = client.get("/v1/things/7").headers["X-Request-ID"]
    second = client.get("/v1/things/7").headers["X-Request-ID"]

    assert first != second


def test_the_signed_in_user_is_logged_by_id(client, read_log_lines):
    client.get("/v1/whoami")

    [line] = request_lines(read_log_lines())
    assert line["user_id"] == "8a1f3c52-6b0e-4f7d-9d2a-1c3e5f7a9b0d"


def test_an_api_error_returns_the_standard_body(client, read_log_lines):
    response = client.post("/v1/events/3/cancel")

    assert response.status_code == 409
    assert response.json() == {
        "error": {
            "code": "already_cancelled",
            "message": "This event was already cancelled.",
            "field": "",
            "request_id": response.headers["X-Request-ID"],
        }
    }
    [line] = request_lines(read_log_lines())
    assert line["status"] == 409


@pytest.mark.parametrize(
    "method, url, body, field",
    [
        ("POST", "/v1/items", {"items": [{"name": "a"}, {"name": ""}]}, "items[1].name"),
        ("POST", "/v1/items", {}, "items"),
        ("GET", "/v1/things/abc", None, "thing_id"),
    ],
)
def test_bad_input_returns_invalid_request_naming_the_field(client, method, url, body, field):
    response = client.request(method, url, json=body)

    assert response.status_code == 422
    error = response.json()["error"]
    assert set(error) == {"code", "message", "field", "request_id"}
    assert error["code"] == "invalid_request"
    assert error["field"] == field
    assert error["message"]
    assert error["request_id"] == response.headers["X-Request-ID"]


@pytest.mark.parametrize(
    "method, url, status, code",
    [
        ("GET", "/v1/no-such-route", 404, "not_found"),
        ("DELETE", "/v1/things/7", 405, "method_not_allowed"),
    ],
)
def test_routing_errors_use_the_standard_body(client, read_log_lines, method, url, status, code):
    response = client.request(method, url)

    assert response.status_code == status
    error = response.json()["error"]
    assert error["code"] == code
    assert error["request_id"] == response.headers["X-Request-ID"]
    [line] = request_lines(read_log_lines())
    assert line["status"] == status


def test_an_unexpected_error_returns_internal_error_without_leaking(client, capsys):
    response = client.get("/v1/crash")

    assert response.status_code == 500
    error = response.json()["error"]
    assert error["code"] == "internal_error"
    assert error["request_id"] == response.headers["X-Request-ID"]
    assert "CS 5001" not in response.text

    captured = capsys.readouterr()
    assert "CS 5001" not in captured.out
    assert "Rhodes Hall" not in captured.err
    [line] = request_lines([json.loads(text) for text in captured.out.splitlines()])
    assert line["status"] == 500
    assert line["error_type"] == "RuntimeError"
    assert "test_app.py" in line["stack"]
