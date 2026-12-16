from app import app


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Hello from Flask CI"


def test_healthz():
    res = app.test_client().get("/healthz")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_about():
    res = app.test_client().get("/about")
    assert res.status_code == 200
    assert res.get_json()["project"] == "DevSecOps EKS"


def test_unknown_route_returns_404():
    res = app.test_client().get("/inconnu")
    assert res.status_code == 404