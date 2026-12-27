# Open-Meteo API Exploration (Postman)

Before building the Python extraction script, the Open-Meteo Weather Forecast API was validated using Postman in a dedicated collection (`Open-Meteo Outdoor Pipeline`).

## Endpoint & Base URL
* **Base URL (Collection Variable `{{Base URL}}`):** `https://api.open-meteo.com`
* **Endpoint:** `/v1/forecast`
* **Method:** `GET`
* **Authentication:** None required (public read-only endpoint)

## Verified Query Parameters (Miskolc Test Case)

| Parameter | Value | Required | Purpose |
| :--- | :--- | :--- | :--- |
| `latitude` | `48.1033` | Yes | Miskolc latitude (WGS84) |
| `longitude` | `20.7781` | Yes | Miskolc longitude (WGS84) |
| `hourly` | `temperature_2m,precipitation_probability,wind_speed_10m` | No | Hourly weather variables for cycling/hiking conditions |
| `models` | `chmi_aladin_seamless` | No | Regional weather model selection |
| `forecast_days` | `3` | No | Forecast horizon (returns 72 hourly rows) |
| `timezone` | `Europe/Budapest` | No | Local timestamps (`GMT+1`) instead of default UTC |

## Validated Variables & Units
* `temperature_2m`: Air temperature at 2 meters above ground (`°C`)
* `precipitation_probability`: Chance of precipitation (`%`)
* `wind_speed_10m`: Sustained wind speed at 10 meters above ground (`km/h`)

## Postman Verification & Checks
* **Happy Path (`200 OK`):** Confirmed JSON response returns `timezone: "Europe/Budapest"`, `hourly_units`, and parallel arrays inside `hourly`.
* **Array Alignment:** Automated post-response script (`Scripts` tab) verified HTTP `200`, timezone match, and equal lengths (`72` items for 3 days) across `time`, `temperature_2m`, `precipitation_probability`, and `wind_speed_10m`.
* **Edge Cases Noted:**
  * Missing `latitude`/`longitude` (e.g., unchecked params) returns `400 Bad Request`.
  * Out-of-range `forecast_days` (e.g., `999`) returns `400 Bad Request` with `"error": true`.
  * Parameter names are case-sensitive (`Hourly` is ignored instead of matching `hourly`).