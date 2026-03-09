# Unix time API

A Flask API that returns the current server time as a Unix timestamp and converts between human-readable dates (ISO 8601) and Unix timestamps.

## Setup

### MacOS / Linux

```bash
python3 -m venv .env
source .env/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
py -m venv .env
.\.env\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the server

```bash
python main.py
```

Server runs on: `http://127.0.0.1:8000`

## API Endpoints

### `GET /` (health check and route listing)

```bash
curl http://127.0.0.1:8000/
```

```json
{
	"status": "ok",
	"endpoints": {
		"GET /time": "Returns current server time as Unix timestamp",
		"GET /to-unix?date=<ISO8601>": "Converts date string to Unix timestamp",
		"GET /from-unix?timestamp=<unix>": "Converts Unix timestamp to ISO 8601 date"
	}
}
```

### `GET /time` (current Unix timestamp)

```bash
curl http://127.0.0.1:8000/time
```

```json
{"unix": 1741531800}
```

### `GET /to-unix` (date to Unix timestamp)

```bash
curl "http://127.0.0.1:8000/to-unix?date=2025-03-09T14:30:00"
```

```json
{"unix": 1741530600}
```

### `GET /from-unix` (Unix timestamp to date)

```bash
curl "http://127.0.0.1:8000/from-unix?timestamp=1741531800"
```

```json
{"datetime": "2025-03-09T14:50:00+00:00"}
```

### Error example (missing parameter)

```bash
curl "http://127.0.0.1:8000/to-unix"
```

```json
{"error": {"type": "bad_request", "message": "Missing 'date' query parameter"}}
```

## Run tests

```bash
pytest -v
```

## Project structure

```
AI_in_the_developer_workflow/
	app/
		__init__.py          # App factory (create_app)
		routes.py            # API endpoints
		errors.py            # JSON error handlers (404, 500)
		logging_config.py    # Request logging
	tests/
		test_time.py
		test_conversions.py
		test_errors.py
	main.py                # Entry point
	conftest.py            # Pytest path config
	requirements.txt
	README.md
```
