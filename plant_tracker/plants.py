import math
from flask import Blueprint, request, jsonify, g

from plant_tracker.auth_helpers import token_required
from plant_tracker.extensions import db
from plant_tracker.models import Plant

plants_bp = Blueprint("plants", __name__)


@plants_bp.post("/plants")
@token_required
def create_plant():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()

    if not name:
        return jsonify({"error": "name is required"}), 400

    plant = Plant(
        name=name,
        species=data.get("species"),
        watering_schedule=data.get("watering_schedule"),
        notes=data.get("notes"),
        user_id=g.user_id,
    )
    db.session.add(plant)
    db.session.commit()

    return (
        jsonify(
            {
                "id": plant.id,
                "name": plant.name,
                "species": plant.species,
                "watering_schedule": plant.watering_schedule,
                "notes": plant.notes,
                "user_id": plant.user_id,
                "created_at": plant.created_at.isoformat(),
            }
        ),
        201,
    )
@plants_bp.get("/plants")
@token_required
def list_plants():
    try:
        page = int(request.args.get("page", 1))
        per_page = int(request.args.get("per_page", 10))
    except ValueError:
        return jsonify({"error": "page and per_page must be integers"}), 400

    if page < 1 or per_page < 1:
        return jsonify({"error": "page and per_page must be positive integers"}), 400

    per_page = min(per_page, 50)
    offset = (page - 1) * per_page

    base_query = Plant.query.filter_by(user_id=g.user_id).order_by(Plant.id.asc())
    total = base_query.count()
    pages = math.ceil(total / per_page) if total > 0 else 0
    plants = base_query.offset(offset).limit(per_page).all()

    return jsonify(
        {
            "items": [
                {
                    "id": plant.id,
                    "name": plant.name,
                    "species": plant.species,
                    "watering_schedule": plant.watering_schedule,
                    "notes": plant.notes,
                    "user_id": plant.user_id,
                    "created_at": plant.created_at.isoformat(),
                }
                for plant in plants
            ],
            "page": page,
            "per_page": per_page,
            "total": total,
            "pages": pages,
        }
    ), 200
@plants_bp.get("/plants/<int:plant_id>")
@token_required
def get_plant(plant_id):
    plant = db.session.get(Plant, plant_id)
    if plant is None:
        return jsonify({"error": "Plant not found"}), 404
    if plant.user_id != g.user_id:
        return jsonify({"error": "Forbidden"}), 403
    return (
        jsonify(
            {
                "id": plant.id,
                "name": plant.name,
                "species": plant.species,
                "watering_schedule": plant.watering_schedule,
                "notes": plant.notes,
                "user_id": plant.user_id,
                "created_at": plant.created_at.isoformat(),
            }
        ),
        200,
    )
@plants_bp.route("/plants/<int:plant_id>", methods=["PATCH"])
@token_required
def update_plant(plant_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return jsonify({"error": "Name is required"}), 400

    plant = Plant.query.filter_by(id=plant_id, user_id=g.user_id).first()
    if plant is None:
        return jsonify({"error": "Plant not found"}), 404

    if "name" in data:
        plant.name = data["name"].strip()
    if "species" in data:
        plant.species = data["species"]
    if "watering_schedule" in data:
        plant.watering_schedule = data["watering_schedule"]
    if "notes" in data:
        plant.notes = data["notes"]

    db.session.commit()

    return jsonify({
        "id": plant.id,
        "name": plant.name,
        "species": plant.species,
        "watering_schedule": plant.watering_schedule,
        "notes": plant.notes,
        "user_id": plant.user_id,
        "created_at": plant.created_at.isoformat() if plant.created_at else None,
    }), 200

@plants_bp.route("/plants/<int:plant_id>", methods=["DELETE"])
@token_required
def delete_plant(plant_id):
    plant = Plant.query.filter_by(id=plant_id, user_id=g.user_id).first()
    if plant is None:
        return jsonify({"error": "Plant not found"}), 404
    elif plant.user_id != g.user_id:
        return jsonify({"error": "Not allowed to delete this plant"}), 403

    db.session.delete(plant)
    db.session.commit()

    return jsonify({"message": "Plant deleted"}), 200