from flask import Blueprint, g
from plant_tracker.auth_helpers import token_required

simple_bp = Blueprint("simple", __name__, url_prefix="/simple")


@simple_bp.route("/")
@token_required
def index():
    return f"Hello from simple, user {g.user_id}!"


@simple_bp.route("/health")
def health():
    return {"status": "ok"}, 200