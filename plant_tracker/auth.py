from datetime import datetime, timedelta, timezone
import jwt
from flask import Blueprint, current_app, g, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from .auth_helpers import token_required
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

@auth_bp.route("/me", methods=["GET"])
@token_required
def get_my_profile():
    user = db.session.get(User, g.user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat() if user.created_at else None,
    }), 200

@auth_bp.route("/me", methods=["PATCH"])
@token_required
def update_my_profile():
    user = db.session.get(User, g.user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    email = data.get("email")
    if email is not None:
        if not isinstance(email, str) or "@" not in email.strip():
            return jsonify({"error": "Invalid email"}), 400

        cleaned_email = email.strip().lower()
        existing = User.query.filter(
            User.email == cleaned_email,
            User.id != user.id,
        ).first()
        if existing:
            return jsonify({"error": "Email already in use"}), 409

        user.email = cleaned_email
        db.session.commit()

    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat() if user.created_at else None,
    }), 200