from app import create_app


def test_to_unix_valid():
    client = create_app().test_client()
    res = client.get("/to-unix?date=2025-03-09T14:30:00")
    assert res.status_code == 200
    data = res.get_json()
    assert "unix" in data
    assert isinstance(data["unix"], int)


def test_to_unix_missing_param():
    client = create_app().test_client()
    res = client.get("/to-unix")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"


def test_to_unix_invalid_date():
    client = create_app().test_client()
    res = client.get("/to-unix?date=not-a-date")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"


def test_from_unix_valid():
    client = create_app().test_client()
    res = client.get("/from-unix?timestamp=1741531800")
    assert res.status_code == 200
    data = res.get_json()
    assert "datetime" in data
    assert "2025-03-09" in data["datetime"]


def test_from_unix_missing_param():
    client = create_app().test_client()
    res = client.get("/from-unix")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"


def test_from_unix_invalid():
    client = create_app().test_client()
    res = client.get("/from-unix?timestamp=abc")
    assert res.status_code == 400
    data = res.get_json()
    assert data["error"]["type"] == "bad_request"
