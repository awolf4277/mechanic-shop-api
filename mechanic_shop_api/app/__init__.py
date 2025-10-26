from flask import Flask, Response
from config import Config  # absolute import (avoids relative import issues)
from .extensions import db, ma
from .models import *  # noqa: F401  (ensures models are registered before create_all)
from .blueprints.customers import customers_bp
from .blueprints.mechanics import mechanics_bp
from .blueprints.service_tickets import service_tickets_bp
import os


def create_app() -> Flask:
    """Application Factory: configure Flask app, extensions, blueprints, and routes."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # Ensure instance folder exists (used for SQLite DB when configured that way)
    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass

    # Initialize extensions
    db.init_app(app)
    ma.init_app(app)

    # Register blueprints with URL prefixes (pluralized resource names)
    app.register_blueprint(customers_bp, url_prefix="/customers")
    app.register_blueprint(mechanics_bp, url_prefix="/mechanics")
    app.register_blueprint(service_tickets_bp, url_prefix="/service-tickets")

    # Health check
    @app.get("/health")
    def health():
        return {"ok": True, "service": "mechanic_shop_api"}

    # Friendly index so "/" isn't a 404
    @app.get("/")
    def index():
        return {
            "ok": True,
            "service": "mechanic_shop_api",
            "try": [
                "/health",
                "/customers/",
                "/mechanics/",
                "/service-tickets/",
            ],
        }

    # Quietly handle favicon requests (stop 404 spam)
    @app.route("/favicon.ico", endpoint="favicon_empty")
    def favicon():
        return Response(status=204)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app
