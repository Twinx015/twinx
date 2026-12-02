from twinx import create_app


def make_client():
    return create_app({"TESTING": True}).test_client()


def test_health():
    assert make_client().get("/api/health").get_json() == {"status": "ok"}


def test_echo():
    res = make_client().post("/api/echo", json={"a": 1})
    assert res.get_json() == {"echo": {"a": 1}}


def test_index():
    assert b"<h1>" in make_client().get("/").data
