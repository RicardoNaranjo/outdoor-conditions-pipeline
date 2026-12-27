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

## Postman Verification
* **Confirmed:** `GET {{Base URL}}/v1/forecast` with Miskolc coordinates (`48.1033`, `20.7781`), `hourly=temperature_2m,precipitation_probability,wind_speed_10m`, `models=chmi_aladin_seamless`, `forecast_days=3`, and `timezone=Europe/Budapest` returned `200 OK` with `hourly_units` and `hourly` arrays.
* **In Progress:** Post-response assertions in the **Scripts** tab (status `200`, timezone match, hourly array length alignment).
* **In Progress:** Negative/edge-case checks (missing coordinates, out-of-range `forecast_days`, parameter casing) and recording observed status codes/error bodies.