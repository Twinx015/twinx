"""twinx"""
from flask import Flask

from .routes import bp


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(APP_NAME="Twinx")
    if config:
        app.config.update(config)
    app.register_blueprint(bp)
    return app


def run() -> None:
    create_app().run(port=5000, debug=True)
