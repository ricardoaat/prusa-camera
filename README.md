# Prusa Camera

Small and simple Python service that polls a PrusaLink printer, grabs a camera snapshot, and uploads it to Prusa Connect while a print is running.

## Requirements

- Python 3.12+
- PrusaLink API key and base URL
- Camera snapshot URL (e.g., uStreamer)
- Prusa Connect token + fingerprint

## Setup

1. Copy the example config:

   ```bash
   cp config.toml.example config.toml
   ```

2. Edit `config.toml` with your printer, camera, and Prusa Connect settings.

3. Install dependencies (uses `uv`):

   ```bash
   uv sync
   ```

   For dev tools and tests:

   ```bash
   uv sync --dev
   ```

## Configuration

Minimum working keys in `config.toml`:

```toml
[printer]
base_url = "http://192.168.1.50"
api_key = "..."
status_endpoint = "/api/v1/status"
poll_sec = 2
poll_before_start = 20

[camera]
snapshot_url = "http://192.168.1.50:8080/snapshot"

[prusaconnect]
token = "..."
fingerprint = "..."
snapshot_url = "https://connect.prusa3d.com/c/snapshot"
```

## Run

```bash
uv run python main.py
```

## Tests

```bash
uv run pytest
```

## Docs

- Camera streaming setup: [docs/ustream.md](docs/ustream.md)
