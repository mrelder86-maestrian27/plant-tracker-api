from flask import Blueprint

simple_bp = Blueprint("simple", __name__, url_prefix="/simple")

@simple_bp.route("/")
def index():
    return "Hello from simple!"

@simple_bp.route("/health")
def health():
    return {"status": "ok"}, 200