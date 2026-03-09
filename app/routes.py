import time
from datetime import datetime, timezone

from flask import Blueprint, jsonify, request

api = Blueprint("api", __name__)


@api.get("/")
def index():
    return jsonify({
        "status": "ok",
        "endpoints": {
            "GET /time": "Returns current server time as Unix timestamp",
            "GET /to-unix?date=<ISO8601>": "Converts date string to Unix timestamp",
            "GET /from-unix?timestamp=<unix>": "Converts Unix timestamp to ISO 8601 date",
        }
    })


@api.get("/time")
def current_time():
    return jsonify({"unix": int(time.time())})


@api.get("/to-unix")
def to_unix():
    date_str = request.args.get("date")
    if not date_str:
        return jsonify(error={"type": "bad_request", "message": "Missing 'date' query parameter"}), 400
    try:
        dt = datetime.fromisoformat(date_str)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return jsonify({"unix": int(dt.timestamp())})
    except ValueError:
        return jsonify(error={"type": "bad_request", "message": "Invalid date format. Use ISO 8601, e.g. 2025-03-09T14:30:00"}), 400


@api.get("/from-unix")
def from_unix():
    ts = request.args.get("timestamp")
    if not ts:
        return jsonify(error={"type": "bad_request", "message": "Missing 'timestamp' query parameter"}), 400
    try:
        ts_float = float(ts)
        dt = datetime.fromtimestamp(ts_float, tz=timezone.utc)
        return jsonify({"datetime": dt.isoformat()})
    except (ValueError, OverflowError, OSError):
        return jsonify(error={"type": "bad_request", "message": "Invalid Unix timestamp"}), 400
