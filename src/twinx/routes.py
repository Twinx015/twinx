from flask import Blueprint, current_app, jsonify, render_template, request

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    return render_template("index.html", title=current_app.config["APP_NAME"])


@bp.get("/api/health")
def health():
    return jsonify(status="ok")


@bp.post("/api/echo")
def echo():
    return jsonify(echo=request.get_json(silent=True) or {})
