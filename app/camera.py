import requests


class Camera:
    TIMEOUT_SEC: int = 5

    def __init__(self, snapshot_url: str) -> None:
        self.snapshot_url = snapshot_url
        self._validate()

    def _validate(self) -> None:
        if not self.snapshot_url:
            raise ValueError("snapshot_url must be a non-empty string")

    def fetch_snapshot_bytes(self) -> bytes:
        """
        Fetch an snapshot from the camera service

        :return: Bytes representing the taken photo
        :rtype: bytes
        """
        r = requests.get(url=self.snapshot_url, timeout=self.TIMEOUT_SEC)
        r.raise_for_status()

        return r.content
