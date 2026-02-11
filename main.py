import logging
import time
from pathlib import Path
from typing import Any

from app.camera import Camera
from app.config import Config
from app.connect import PrusaConnect
from app.printer import Printer

logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s [%(levelname)s] %(message)s"
)


def compute_backoff(attempt: int, base: float, cap: float) -> float:
    """
    Compute the backoff delay based on the number of attempts, with a base delay and a maximum cap.
    """
    return min(cap, base * (2**attempt))


def run(
    printer: Printer,
    camera: Camera,
    prusa_connect: PrusaConnect,
    poll_before_start: int,
    poll_sec: int,
) -> int:
    error_attempts: int = 0

    while True:
        try:
            if printer.is_printing():
                logging.info("Printer is printing, taking snapshot")
                image_bytes: bytes = camera.fetch_snapshot_bytes()
                logging.info("Uploading snapshot to printer...")
                prusa_connect.upload_snapshot(image_bytes)
                time.sleep(poll_sec)
            else:
                logging.debug("Printer is not printing, waiting for print to start")
                time.sleep(poll_before_start)

        except Exception as e:
            logging.error(f"Error while checking printer status: {e}")

            delay = compute_backoff(error_attempts, base=5, cap=300)
            error_attempts += 1
            logging.warning(
                "Backing off for %.1f seconds (attempt %d)", delay, error_attempts
            )
            time.sleep(delay)


def main():
    config_path: Path = Path("./config.toml")
    config: Config = Config(config_path=config_path)
    cfg: dict[str, Any] = config.get_config()

    # Printer config
    base_url = cfg["printer"]["base_url"]
    api_key = cfg["printer"]["api_key"]
    status_endpoint = cfg["printer"]["status_endpoint"]
    poll_before_start = cfg["printer"].get("poll_before_start", 60)
    poll_sec = cfg["printer"].get("poll_sec", 10)

    # Camera config
    snapshot_url = cfg["camera"]["snapshot_url"]

    # Prusa Connect config
    token = cfg["prusaconnect"]["token"]
    fingerprint = cfg["prusaconnect"]["fingerprint"]
    prusa_snapshot_url = cfg["prusaconnect"]["snapshot_url"]

    printer: Printer = Printer(
        base_url=base_url, api_key=api_key, status_endpoint=status_endpoint
    )

    camera: Camera = Camera(snapshot_url)

    prusa_connect = PrusaConnect(token, fingerprint, prusa_snapshot_url)

    try:
        return run(printer, camera, prusa_connect, poll_before_start, poll_sec)
    except KeyboardInterrupt:
        logging.info("Exiting due to keyboard interrupt")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
