# Outdoor Conditions Pipeline 🚴🥾

Welcome to my **Outdoor Conditions Pipeline** repository! This space documents the Python, SQLite, and ETL workflows I build to fetch weather forecast data, normalize it into a local database, and score practical time windows for outdoor activities like cycling and hiking.

## 🎯 Repository Goals
- Build a reproducible, API-driven ETL pipeline (Extract → Transform → Load) without relying on manual forecast checks or copy-paste.
- Practice raw JSON archiving, tabular cleaning in Python, and idempotent loading into SQLite.
- Document design trade-offs, scoring rules, and data-quality checks clearly so every step is explainable and auditable.
- Be transparent about AI-assisted development while learning my first practical steps in Python and SQL.

---

## 📊 Progress Overview

| Phase | What's Actually in Place / Focus | Status |
| :--- | :--- | :--- |
| **Phase 1: API Exploration & Setup** | Open-Meteo endpoint tested in Postman, project folders (`config/`, `data/`, `src/`, `sql/`), and local `venv` | ✅ Done |
| **Phase 2: Extract & Transform (Python)** | `extract.py` (raw JSON backup) and `transform.py` (flattening hourly arrays + `bike_score`/`hike_score` rules) | ⏳ In Progress |
| **Phase 3: SQLite Load & Checks (SQL)** | `load_sqlite.py` with composite `PRIMARY KEY` for idempotent runs, plus `sql/best_windows.sql` | ⏳ In Progress |
| **Phase 4: Docs, Decisions & Visuals** | Expanding `docs/decisions.md`, adding verification notes, and exporting sample outputs/screenshots | 🛑 Pending |

---

## 📓 Project Logbook

In this section, I record pipeline modules and ETL iterations. Click on each entry to expand the details!

<details>
<summary><b>Extract: Open-Meteo Forecast Client</b></summary>

- **What I'm building:** HTTP extraction script targeting the public Open-Meteo forecast API (no API key required) for configured routes and trailheads.
- **Artifacts:** `config/locations.json`, `src/extract.py`, and archived snapshots in `data/raw/` (gitignored).
- **Personal Notes:**
  - Inspected `GET /v1/forecast` in Postman first to verify `200 OK` responses, units (`km/h`, `mm`), and null handling.
  - Saving raw JSON payloads before transforming allows debugging and reproducibility without hitting the API repeatedly.

</details>

<details>
<summary><b>Transform: Hourly Flattening & Activity Scoring</b></summary>

- **What I'm building:** Python (`pandas`) module that flattens Open-Meteo's nested hourly arrays into clean rows and computes rule-based scores for cycling and hiking.
- **Artifacts:** `src/transform.py`
- **Personal Notes:**
  - Cycling (`bike_score`): penalizes rain, wind gusts, and wet/freezing surfaces.
  - Hiking (`hike_score`): tolerates moderate wind better on sheltered trails, but penalizes recent precipitation and high `soil_moisture` (muddy/slippery climbs).
  - Keeping weather facts separate from activity scoring makes it easy to adjust weights later without re-downloading data.

</details>

<details>
<summary><b>Load: Local SQLite & Verification Queries</b></summary>

- **What I'm building:** Local SQLite database (`data/outdoor_conditions.db`) with a composite `PRIMARY KEY` (`location_id`, `forecast_time`) to prevent duplicate rows on re-runs.
- **Artifacts:** `src/load_sqlite.py`, `sql/best_windows.sql`
- **Personal Notes:**
  - SQLite requires zero server setup on Windows 10 and keeps the entire dataset in a single inspectable `.db` file.
  - Verification queries filter dry, low-wind windows and check for unexpected nulls or missing hours.

</details>

---

## 🤖 AI Usage & Transparency Note

This repository is a hands-on learning project created while taking my first steps in Python and SQL. I use AI tools as a copilot to speed up initial script scaffolding and syntax checks.

The parts defined, verified, and owned directly by me include:
- The real-world problem framing and activity-specific scoring criteria (cycling vs. hiking).
- Inspecting the Open-Meteo endpoint, parameters, and JSON structure in Postman.
- Reviewing and understanding the ETL flow, primary keys, and idempotent load logic.
- Spot-checking pipeline outputs against regular forecast apps and documenting limitations.

---

## ⚠️ Current Limitations & Next Steps
- **Forecast vs. actuals:** Currently stores forecast runs only; adding a `fetched_at` snapshot table will allow accuracy tracking later.
- **Terrain nuance:** Elevation, tree cover, and trail closures are not yet modeled.
- **v2:** Move scoring calculations into SQL views and add lightweight data-quality checks (row counts, null spikes, out-of-range values).

---

## 🛠️ Technologies & Tools
- **API Inspection:** Postman
- **Language & ETL:** Python 3.x (`requests`, `pandas`, `sqlite3`)
- **Database:** SQLite (local `.db` file; optional DB Browser for SQLite for quick inspection)
- **Editor & Workflow:** Visual Studio Code (VS Code)
- **Version Control:** Git & GitHub (with `data/raw/` and `.venv/` ignored)

💡 *This repository is updated periodically as I build, test, and refactor each stage of the pipeline.*