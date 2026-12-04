from datetime import datetime, timedelta, timezone
import jwt
from flask import Blueprint, current_app, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash

from .extensions import db
from .models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "error": "validation_error",
            "message": "Request body must be JSON",
        }), 400

    email = data.get("email")
    if not isinstance(email, str) or not email.strip():
        return jsonify({
            "error": "validation_error",
            "message": "Email is required",
        }), 400
    email = email.strip().lower()
    if len(email) > 255:
        return jsonify({
            "error": "validation_error",
            "message": "Email must be 255 characters or fewer",
        }), 400

    password = data.get("password")
    if not isinstance(password, str) or not password:
        return jsonify({
            "error": "validation_error",
            "message": "Password is required",
        }), 400
    if len(password) < 8:
        return jsonify({
            "error": "validation_error",
            "message": "Password must be at least 8 characters",
        }), 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({
            "error": "validation_error",
            "message": "Email already in use",
        }), 409

    user = User(
        email=email,
        password_hash=generate_password_hash(password),
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat() if user.created_at else None,
    }), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({"error": "Invalid credentials"}), 401

    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid credentials"}), 401

    lifetime = current_app.config["JWT_LIFETIME_SECONDS"]
    exp = datetime.now(timezone.utc) + timedelta(seconds=lifetime)

    payload = {
        "sub": str(user.id),
        "role": getattr(user, "role", "user"),
        "exp": exp,
    }
    token = jwt.encode(
        payload,
        current_app.config["JWT_SECRET"],
        algorithm="HS256",
    )

    return jsonify({"access_token": token}), 200