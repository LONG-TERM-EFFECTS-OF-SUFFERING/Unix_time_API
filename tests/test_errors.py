from app import create_app


def test_unknown_route_404():
    client = create_app().test_client()
    res = client.get("/nope")
    assert res.status_code == 404
    data = res.get_json()
    assert data["error"]["type"] == "not_found"
