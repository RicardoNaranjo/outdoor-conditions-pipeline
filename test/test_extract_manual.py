"""Manual learning & smoke-test harness for src/extract.py.

Run from the project root in PowerShell:
    $env:PYTHONPATH="src"; python tests/test_extract_manual.py
"""

from __future__ import annotations

import json
import logging
import sys
import tempfile
from pathlib import Path
import requests

# Ensure repo root and src/ are importable regardless of how the script is invoked
REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "src"
for path in (str(REPO_ROOT), str(SRC_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)

import extract  # noqa: E402

# Choose 1, 2, 3, 4, 5, or "all"
RUN_CHUNK: int | str = "all"


def chunk_1_imports_and_logging() -> None:
    """Chunk 1: Imports, Constants & Logging Setup."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        force=True,
    )
    logger = logging.getLogger("test_extract_manual")
    logger.info("Chunk 1 OK | requests=%s", requests.__version__)
    logger.info("Endpoint=%s", extract.OPEN_METEO_URL)
    logger.info("Default hourly vars=%s", extract.DEFAULT_HOURLY_VARIABLES)


def chunk_2_mock_config_and_loader(tmp_path: Path) -> list[dict]:
    """Chunk 2: Mock Config + load_locations()."""
    sample_locations = [
        {"name": "Miskolc", "latitude": 48.1035, "longitude": 20.7784},
        {"name": "Budapest", "latitude": 47.4979, "longitude": 19.0402},
    ]

    list_file = tmp_path / "locations_list.json"
    dict_file = tmp_path / "locations_dict.json"
    bad_file = tmp_path / "locations_bad.json"

    list_file.write_text(json.dumps(sample_locations, indent=2), encoding="utf-8")
    dict_file.write_text(
        json.dumps({"locations": sample_locations}, indent=2), encoding="utf-8"
    )
    bad_file.write_text(json.dumps({"unexpected": "shape"}), encoding="utf-8")

    from_list = extract.load_locations(list_file)
    from_dict = extract.load_locations(dict_file)

    assert len(from_list) == 2 and from_list[0]["name"] == "Miskolc"
    assert len(from_dict) == 2 and from_dict[1]["name"] == "Budapest"

    try:
        extract.load_locations(bad_file)
        raise AssertionError("Expected ValueError for malformed locations JSON")
    except ValueError as exc:
        print("Chunk 2 OK | Caught expected ValueError:", exc)

    return from_list


def chunk_3_single_api_call(location: dict) -> dict:
    """Chunk 3: Single API Call + Response Inspection."""
    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "hourly": ",".join(extract.DEFAULT_HOURLY_VARIABLES),
        "timezone": "auto",
        "forecast_days": 2,
    }

    response = requests.get(extract.OPEN_METEO_URL, params=params, timeout=15)
    print("Chunk 3 | Status:", response.status_code)
    print("Chunk 3 | URL:", response.url)
    response.raise_for_status()

    payload = response.json()
    hourly = payload.get("hourly", {})
    print("Chunk 3 | Top keys:", list(payload.keys()))
    print("Chunk 3 | Hourly keys:", list(hourly.keys()))
    print("Chunk 3 | Timestamps:", len(hourly.get("time", [])))
    return payload


def chunk_4_contract_and_guardrails(location: dict) -> dict:
    """Chunk 4: fetch_location_forecast() Contract & Guardrails."""
    payload = extract.fetch_location_forecast(location)
    assert "hourly" in payload and "time" in payload["hourly"]
    print("Chunk 4 OK | Valid payload keys:", list(payload.keys()))

    original_get = requests.get

    class _FakeBadResponse:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict:
            return {"latitude": location["latitude"], "longitude": location["longitude"]}

    requests.get = lambda *args, **kwargs: _FakeBadResponse()
    try:
        extract.fetch_location_forecast(location)
        raise AssertionError("Expected ValueError for missing hourly key")
    except ValueError as exc:
        print("Chunk 4 OK | Caught expected guardrail ValueError:", exc)
    finally:
        requests.get = original_get

    return payload


def chunk_5_loop_and_temp_save(locations: list[dict], tmp_path: Path) -> None:
    """Chunk 5: Loop, Filename Sanitization & Temp Fixture Save."""
    temp_raw_dir = tmp_path / "raw_fixtures"
    temp_raw_dir.mkdir(parents=True, exist_ok=True)

    for location in locations:
        payload = extract.fetch_location_forecast(location)
        filename = location["name"].lower().replace(" ", "_") + "_forecast.json"
        output_path = temp_raw_dir / filename
        output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

        reloaded = json.loads(output_path.read_text(encoding="utf-8"))
        print(
            f"Chunk 5 OK | {output_path.name} | "
            f"bytes={output_path.stat().st_size} | "
            f"hours={len(reloaded['hourly']['time'])}"
        )


def main() -> None:
    selected = {1, 2, 3, 4, 5} if RUN_CHUNK == "all" else {int(RUN_CHUNK)}

    with tempfile.TemporaryDirectory(prefix="weather_etl_") as tmp_str:
        tmp_path = Path(tmp_str)
        locations = [
            {"name": "Miskolc", "latitude": 48.1035, "longitude": 20.7784},
            {"name": "Budapest", "latitude": 47.4979, "longitude": 19.0402},
        ]

        if 1 in selected:
            chunk_1_imports_and_logging()
        if 2 in selected:
            locations = chunk_2_mock_config_and_loader(tmp_path)
        if 3 in selected:
            chunk_3_single_api_call(locations[0])
        if 4 in selected:
            chunk_4_contract_and_guardrails(locations[0])
        if 5 in selected:
            chunk_5_loop_and_temp_save(locations, tmp_path)


if __name__ == "__main__":
    main()