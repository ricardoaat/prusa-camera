import requests


class PrusaConnect:
    def __init__(self, token: str, fingerprint: str, snapshot_url: str) -> None:
        self.token = token
        self.fingerprint = fingerprint
        self.snapshot_url = snapshot_url
        self._validate()

    def _validate(self) -> None:
        if not self.snapshot_url:
            raise ValueError("snapshot_url must be a non-empty string")

    def upload_snapshot(self, image_bytes: bytes) -> None:
        headers = {
            "Token": self.token,
            "Fingerprint": self.fingerprint,
            "Content-Type": "image/jpeg",
        }
        r = requests.put(
            self.snapshot_url, headers=headers, data=image_bytes, timeout=10
        )
        r.raise_for_status()
