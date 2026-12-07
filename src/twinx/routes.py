from __future__ import annotations

import json
import urllib.error
import urllib.request

from flask import Blueprint, current_app, jsonify, render_template, request

bp = Blueprint("main", __name__)


class MusicAPIError(RuntimeError):
    """Raised when the music API cannot be reached or returns bad data."""


def fetch_music(url: str) -> dict:
    """Fetch listening stats from the music API."""
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=5) as res:
            payload = json.load(res)
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
        raise MusicAPIError("Could not reach the music API.") from exc

    if not isinstance(payload, dict):
        raise MusicAPIError("The music API returned an unexpected response.")
    return payload


@bp.get("/")
def index():
    return render_template("home.html", title=current_app.config["APP_NAME"])


@bp.get("/music")
def music():
    try:
        data = fetch_music(current_app.config["MUSIC_API_URL"])
    except MusicAPIError as exc:
        return (
            render_template("music.html", title="Music", music=None, error=str(exc)),
            502,
        )
    return render_template("music.html", title="Music", music=data, error=None)


@bp.get("/api/health")
def health():
    return jsonify(status="ok")


@bp.post("/api/echo")
def echo():
    return jsonify(echo=request.get_json(silent=True) or {})
