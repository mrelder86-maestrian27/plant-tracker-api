from dotenv import load_dotenv

load_dotenv()

from flask import Flask, jsonify
from config import DevelopmentConfig, TestingConfig, ProductionConfig
from .extensions import db, migrate

def create_app(config_name=None):
    app = Flask(__name__)

    configs = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }
    config_class = configs.get(config_name, DevelopmentConfig)
    app.config.from_object(config_class)

    print(
        f"[STARTUP] Config: {config_class.__name__} | DB: {app.config.get('SQLALCHEMY_DATABASE_URI')}"
    )

    db.init_app(app)
    from . import models
    migrate.init_app(app, db)

    from .simple import simple_bp
    from .auth import auth_bp
    from .plants import plants_bp

    app.register_blueprint(simple_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(plants_bp)

    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({"error": "Bad request"}), 400
    @app.errorhandler(403)
    def forbidden(error):
        return jsonify({"error": "Forbidden"}), 403
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Not found"}), 404
    @app.errorhandler(500)
    def internal_server_error(error):
        return jsonify({"error": "Internal server error"}), 500
    
    @app.get("/health")
    def health():
        return {"status": "ok"}, 200
    
    return app