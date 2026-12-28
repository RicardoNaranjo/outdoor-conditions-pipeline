import json
import logging
from pathlib import Path
import requests

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
LOCATIONS_PATH = BASE_DIR / "config" / "locations.json"
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

DEFAULT_HOURLY_VARIABLES = [
    "temperature_2m",
    "precipitation",
    "wind_speed_10m",
    "wind_gusts_10m",
]


def load_locations(locations_path: Path = LOCATIONS_PATH) -> list[dict]:
    """Function locations"""
    with locations_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Supports either [{"name": ..., "latitude": ..., "longitude": ...}]
    # or {"locations": [...]}
    if isinstance(data, dict) and "locations" in data:
        return data["locations"]
    if isinstance(data, list):
        return data
    raise ValueError(f"Unexpected JSON structure in {locations_path}")


def fetch_location_forecast(
    location: dict,
    hourly_variables: list[str] | None = None,
    timeout: int = 15,
) -> dict:
    """Fetch the two-day hourly forecast for a location from Open-Meteo."""
    variables = hourly_variables or DEFAULT_HOURLY_VARIABLES
    name = location["name"]

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "hourly": ",".join(variables),
        "timezone": "auto",
        "forecast_days": 2,
    }

    response = requests.get(OPEN_METEO_URL, params=params, timeout=timeout)
    response.raise_for_status()
    payload = response.json()

    if "hourly" not in payload or "time" not in payload["hourly"]:
        raise ValueError(f"Unexpected Open-Meteo payload for {name}")

    logger.info("Fetched %d hourly records for %s", len(payload["hourly"]["time"]), name)
    return payload
if __name__ == "__main__":
    raw_dir = BASE_DIR / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    for location in load_locations():
        payload = fetch_location_forecast(location)
        filename = location["name"].lower().replace(" ", "_") + "_forecast.json"
        output_path = raw_dir / filename
        output_path.write_text(
            json.dumps(payload, indent=2),
            encoding="utf-8",
        )
        print(f"Saved {output_path}")