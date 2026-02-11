import logging
import tomllib
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class Config:
    """
    Config fetches and store configuration from a config.toml file
    """

    config: dict[str, Any] = {}

    def __init__(self, config_path: Path | None):
        logging.info(f"Loading config from {config_path}")
        path: Path
        if config_path is None:
            path = Path("config.toml")
        else:
            path = config_path

        with path.open("rb") as f:
            self.config = tomllib.load(f)
            logging.info("Config loaded successfully")

    def get_config(self) -> dict[str, Any]:
        return self.config
