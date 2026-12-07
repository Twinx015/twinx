import pytest

from twinx import create_app, routes

SAMPLE_MUSIC = {
    "hours": {
        "all_time": "139h 03m",
        "all_time_minutes": 8343,
        "this_week": "15h 24m",
        "this_week_minutes": 924,
        "today": "2h 03m",
        "today_minutes": 123,
    },
    "last_7_days": [
        {"day": "-1d", "offline": 36, "online": 0},
        {"day": "today", "offline": 30, "online": 0},
    ],
    "played_today": 29,
    "plays": {"combined": 2055, "offline": 1798, "online": 257},
    "this_week": {
        "last_week_plays": 361,
        "percent_of_last_week": 64,
        "plays": 232,
    },
    "top_artist": {"name": "T-Series", "plays": 223},
    "top_song": {"name": "Co2", "plays": 183},
    "top_songs": [
        {"minutes": 500, "plays": 183, "rank": 1, "time": "8h 20m", "title": "Co2"}
    ],
    "unique_songs": 327,
    "updatedAt": "2026-12-02T12:21:06.059228+00:00",
}


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()


def test_health(client):
    assert client.get("/api/health").get_json() == {"status": "ok"}


def test_echo(client):
    res = client.post("/api/echo", json={"a": 1})
    assert res.get_json() == {"echo": {"a": 1}}


def test_home(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"<h1>" in res.data
    assert b"css/global.css" in res.data
    assert b"css/home.css" in res.data
    assert b"css/music.css" not in res.data


def test_music(client, monkeypatch):
    monkeypatch.setattr(routes, "fetch_music", lambda url: SAMPLE_MUSIC)
    res = client.get("/music")
    assert res.status_code == 200
    assert b"Co2" in res.data
    assert b"T-Series" in res.data
    assert b"css/global.css" in res.data
    assert b"css/music.css" in res.data
    assert b"css/home.css" not in res.data


def test_music_upstream_error(client, monkeypatch):
    def fail(url):
        raise routes.MusicAPIError("Could not reach the music API.")

    monkeypatch.setattr(routes, "fetch_music", fail)
    res = client.get("/music")
    assert res.status_code == 502
    assert b"Could not reach the music API." in res.data
