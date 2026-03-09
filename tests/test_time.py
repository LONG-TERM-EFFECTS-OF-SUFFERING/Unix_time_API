from app import create_app


def test_time_returns_unix():
    client = create_app().test_client()
    res = client.get("/time")
    assert res.status_code == 200
    data = res.get_json()
    assert "unix" in data
    assert isinstance(data["unix"], int)
