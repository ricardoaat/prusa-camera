import pytest
import requests
import responses

from app.camera import Camera


@responses.activate
def test_capture() -> None:
    fake_pic: bytes = b"FAKE_JPG_DATA"
    responses.get(
        "http://test/snapshot",
        body=fake_pic,
        status=200,
        content_type="image/png",
    )

    camera = Camera(snapshot_url="http://test/snapshot")

    image_bytes: bytes = camera.fetch_snapshot_bytes()

    assert image_bytes == fake_pic

    assert len(responses.calls) == 1


@responses.activate
def test_capture_raises_for_http_error() -> None:
    responses.get(
        "http://test/snapshot",
        body=b"error",
        status=500,
        content_type="text/plain",
    )

    camera = Camera(snapshot_url="http://test/snapshot")

    with pytest.raises(requests.HTTPError):
        camera.fetch_snapshot_bytes()
