from flask import Blueprint, g, jsonify
from plant_tracker.auth_helpers import token_required
from plant_tracker.extensions import db
from plant_tracker.models import User

simple_bp = Blueprint("simple", __name__, url_prefix="/simple")


@simple_bp.route("/")
@token_required
def index():
    return f"Hello from simple, user {g.user_id}!"


@simple_bp.route("/health")
def health():
    return {"status": "ok"}, 200


@simple_bp.route("/admin/ping", methods=["GET"])
@token_required
def admin_ping():
    user = db.session.get(User, g.user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    if user.role != "admin":
        return jsonify({"error": "Forbidden"}), 403

    return jsonify({"message": "admin ok"}), 200