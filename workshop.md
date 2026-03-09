# AI in the developer workflow

## Generate API

### Prompt (generate API)

Create a Flask API with the following endpoints:

- `GET /time`: returns the current server time as a Unix timestamp.

- `GET /to-unix?date=<datetime_string>`: converts a human-readable date/time string (ISO 8601 format, e.g. `2025-03-09T14:30:00`) to a Unix timestamp.

- `GET /from-unix?timestamp=<unix_timestamp>`: converts a Unix timestamp (e.g. `1741531800`) to a human-readable ISO 8601 date/time string.

Requirements:

- Return all responses as JSON with appropriate keys (e.g. `{ "unix": 1741531800}, {"datetime": "2025-03-09T14:30:00+00:00" }`).

- All conversions should use UTC.

---

To this point a working `app.py` was delivered with the requested endpoints

### Improve the file structure

The next step was to put the generated code into a better structure. I selected the same used in the example:

```
AI_in_the_developer_workflow/
	app/
		__init__.py          # App factory (create_app)
		routes.py            # /time, /to-unix, /from-unix endpoints
		errors.py            # Custom 404/500 JSON error handlers
		logging_config.py    # Request logging (method, path, status, duration)
	tests/
		test_time.py         # Tests for GET /time
		test_conversions.py  # Tests for /to-unix and /from-unix
		test_errors.py       # Tests for invalid input & 404
		requirements.txt
	main.py                # Entry point
	conftest.py            # Pytest path config
	README.md
	.gitignore
```

## Improve code

### Prompt (improve code)

Enhance this Flask API:

1. Logging: add structured request logging for every request, log the HTTP method, path, status code, and response time in milliseconds.

2. Error handling: add custom JSON error handlers for `404` and `500` errors returning a consistent format:

	```json
	{ "error": {"type": "not_found", "message": "Route not found"} }
	```

3. Input validation improvements: For the `/to-unix` and `/from-unix` endpoints, return structured error responses in the same `{ "error": {"type": "...", "message": "..."} }` format instead of plain `{ "error": "..." }` strings.

4. Add a `GET /` health-check endpoint that returns `{ "status": "ok" }` and lists available routes.

Keep the app factory pattern (create_app) and separated files (`routes.py`, `errors.py` and `logging_config.py`).

## Tests

### Prompt (tets)

#### `GET /` (health check)

Returns 200 and JSON contains `"status": "ok"`.

#### `GET /time`

- Returns `200`.

- Response JSON has a `"unix"` key with an integer value.

####  GET `/to-unix`

- Valid date (`2025-03-09T14:30:00`) returns `200` with `"unix"` as an integer.

- Missing date param returns `400` with `error.type == "bad_request"`.

- Invalid date string returns `400` with `error.type == "bad_request"`.

- Date with timezone info (`2025-03-09T14:30:00+05:00`) is handled correctly.

####  GET `/from-unix`

- Valid timestamp (`1741531800`) returns `200` with `"datetime"` containing `"2025-03-09"`.

- Missing timestamp param returns `400` with `error.type == "bad_request"`.

- Non-numeric timestamp returns `400` with `error.type == "bad_request"`.

#### 404 handling

Unknown route returns `404` with `error.type == "not_found"`.

## Documentation

### Prompt (documentation)

Write a the documentation for this Flask API project. Include the following sections:

1. Project title and description:

2. Prerequisites.

3. Setup.

4. Run the server.

5. API Endpoints with curl examples and expected responses.

6. Run tests.

### Result

````md

````
