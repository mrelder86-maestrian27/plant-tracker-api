from flask import Blueprint, g, jsonify, request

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
    plants = Plant.query.filter_by(user_id=g.user_id).all()
    return jsonify(
        [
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
        ]
    )
@plants_bp.get("/plants/<int:plant_id>")
@token_required
def get_plant(plant_id):
    plant = db.session.get(Plant, plant_id)
    if plant is None:
        return jsonify({"error": "Plant not found"}), 404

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