# Learning Log

## PowerShell
### What I tested:
```powershell
New-Item -Path .\learning_log.md -ItemType File -Force

## Postman

### What I tested:
Created de collection in postman for a GET request.
Package installed: requests (HTTP client library so Python can call Open-Meteo like Postman).

### Key takeaway:

### fix:

## Python
### What I wrote:
Created config/locations.json as a JSON array ([]) of route objects ({}) containing name, latitude, and longitude.

### Key takeaway:
JSON uses double-quoted keys, strict types, and no trailing commas or comments, mapping directly into Python lists and dicts via json.load().

### fix:
Keep key names matched to extract.py (name, latitude, longitude) to avoid a KeyError. Validate JSON syntax before running the pipeline.

### SQL
### What I queried:

### Key takeaway:

### fix: