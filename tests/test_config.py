from pathlib import Path

from app.config import Config


def test_loads_config_from_explicit_path(tmp_path: Path) -> None:
    config_path = tmp_path / "custom.toml"
    config_path.write_text(
        """
[printer]
base_url = "http://printer.local"
api_key = "secret"
status_endpoint = "/api/v1/status"

[camera]
snapshot_url = "http://camera.local/snapshot"
out_dir = "./snapshots"
""",
        encoding="utf-8",
    )

    config = Config(config_path=config_path)

    cfg = config.get_config()

    assert cfg["printer"]["base_url"] == "http://printer.local"
    assert cfg["printer"]["api_key"] == "secret"
    assert cfg["camera"]["out_dir"] == "./snapshots"


def test_defaults_to_config_toml_in_cwd(tmp_path: Path, monkeypatch) -> None:
    config_path = tmp_path / "config.toml"
    config_path.write_text(
        """
[printer]
base_url = "http://default.local"
api_key = "default"
status_endpoint = "/api/v1/status"

[camera]
snapshot_url = "http://default.local/snapshot"
out_dir = "./snapshots"
""",
        encoding="utf-8",
    )

    monkeypatch.chdir(tmp_path)

    config = Config(config_path=None)

    cfg = config.get_config()

    assert cfg["printer"]["base_url"] == "http://default.local"
    assert cfg["camera"]["snapshot_url"] == "http://default.local/snapshot"
