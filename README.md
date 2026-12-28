# Outdoor Conditions Pipeline 🚴🥾

A learning project where I fetch hourly weather forecasts from the Open-Meteo API, reshape the data in Python, and store it in a local SQLite database to find good windows for cycling and hiking.

I am early in my Python and SQL studies, so this repo focuses on **clear fundamentals, honest documentation, and steady progress** rather than over-engineered code.

## 📚 Docs & Learning Trail
- [Postman Notes](docs/postman_notes.md) — API checks, units, and sample responses
- [Decisions](docs/decisions.md) — Why I chose JSON route configs and SQLite
- [Learning Log](docs/learning_log.md) — Concepts learned, bugs hit, and fixes (in progress)

## 📊 Where Things Stand
| Stage | Focus | Status |
| :--- | :--- | :--- |
| **1. API Check** | Tested Open-Meteo in Postman & wrote notes | ✅ Done |
| **2. Config & Extract** | `config/locations.json` + `src/extract.py` | ⏳ In progress |
| **3. Transform & Load** | Flatten JSON, score ride/hike hours, save to SQLite | 🛑 Planned |
| **4. SQL Queries** | Practice `SELECT`, `WHERE`, `GROUP BY` in `sql/best_windows.sql` | 🛑 Planned |

## 🤖 How I Use AI
I use AI as a study buddy to explain syntax and draft starter code. I own testing the API in Postman, editing the config/scripts, checking outputs by hand, and writing down what breaks along the way.

## 🛠️ Stack (Planned / In Use)
- **API testing:** Postman
- **Python:** `requests`, built-in `json` and `sqlite3` (keeping dependencies light)
- **Database:** SQLite (`data/outdoor_conditions.db`)
- **Workflow:** VS Code, Git, GitHub