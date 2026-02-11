import pytest
import requests
import responses

from app.printer import Printer


@responses.activate
def test_is_printing_true_when_state_printing() -> None:
    responses.get(
        "http://printer.local/api/v1/status",
        json={"printer": {"state": "PRINTING"}},
        status=200,
    )

    printer = Printer(base_url="http://printer.local", api_key="secret")

    assert printer.is_printing() is True

    assert len(responses.calls) == 1


@responses.activate
def test_is_printing_false_when_state_idle() -> None:
    responses.get(
        "http://printer.local/api/v1/status",
        json={"printer": {"state": "IDLE"}},
        status=200,
    )

    printer = Printer(base_url="http://printer.local", api_key="secret")

    assert printer.is_printing() is False


@responses.activate
def test_is_printing_raises_for_http_error() -> None:
    responses.get(
        "http://printer.local/api/v1/status",
        json={"error": "server"},
        status=500,
    )

    printer = Printer(base_url="http://printer.local", api_key="secret")

    with pytest.raises(requests.HTTPError):
        printer.is_printing()


@responses.activate
def test_is_printing_raises_when_state_missing() -> None:
    responses.get(
        "http://printer.local/api/v1/status",
        json={"printer": {}},
        status=200,
    )

    printer = Printer(base_url="http://printer.local", api_key="secret")

    with pytest.raises(RuntimeError):
        printer.is_printing()


@pytest.mark.parametrize(
    "base_url,api_key",
    [
        ("", "secret"),
        ("http://printer.local", ""),
    ],
)
def test_printer_rejects_invalid_config(base_url: str, api_key: str) -> None:
    with pytest.raises(ValueError):
        Printer(base_url=base_url, api_key=api_key)
