"""twinx"""
import os

from flask import Flask

from .routes import bp


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(
        APP_NAME="Twinx",
        MUSIC_API_URL=os.environ.get(
            "MUSIC_API_URL",
            "http://localhost:5000/music/fetch?key=twinzler",
        ),
    )
    if config:
        app.config.update(config)
    app.register_blueprint(bp)
    return app


def run() -> None:
    # Port 5000 is used by the music API, so the site runs on 5001 by default.
    port = int(os.environ.get("PORT", "5001"))
    create_app().run(port=port, debug=True)
