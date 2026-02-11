import logging
from enum import Enum

import requests

logger = logging.getLogger(__name__)


class PrinterStatus(Enum):
    PRINTING = "PRINTING"
    IDLE = "IDLE"


class Printer:
    TIMEOUT_SEC: int = 5

    def __init__(
        self, base_url: str, api_key: str, *, status_endpoint: str = "/api/v1/status"
    ) -> None:
        self.base_url = base_url
        self.api_key = api_key
        self.status_endpoint = status_endpoint
        self._validate()

    def _validate(self) -> None:
        if not self.api_key:
            raise ValueError("api key must be a non-empty string")
        if not self.base_url:
            raise ValueError("base url must be a non-empty string")

    def _get_state(self) -> PrinterStatus:
        url: str = f"{self.base_url}{self.status_endpoint}"
        headers = {"X-Api-Key": self.api_key}
        r = requests.get(url, headers=headers, timeout=self.TIMEOUT_SEC)
        r.raise_for_status()
        data = r.json()
        state: str | None = data.get("printer").get("state")
        logger.info(f"Printer state: {state}")
        if state is None:
            raise RuntimeError(
                "Could not get printer state from response, check the API response structure and update the code accordingly"
            )
        return PrinterStatus(state)

    def is_printing(self) -> bool:
        state: PrinterStatus = self._get_state()

        return state == PrinterStatus.PRINTING
