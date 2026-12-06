from dotenv import load_dotenv

load_dotenv()

from flask import Flask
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
    
    return app