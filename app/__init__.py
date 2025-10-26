from flask import Flask, jsonify
from .extensions import db, ma
from . import models  # ensure models are imported for metadata binding
from .customers import bp as customers_bp
from .mechanics import bp as mechanics_bp
from .service_tickets import bp as service_tickets_bp
import config

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = config.SQLALCHEMY_DATABASE_URI
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = config.SECRET_KEY

    db.init_app(app)
    ma.init_app(app)

    # Register blueprints (plural prefixes per assignment)
    app.register_blueprint(customers_bp, url_prefix="/customers")
    app.register_blueprint(mechanics_bp, url_prefix="/mechanics")
    app.register_blueprint(service_tickets_bp, url_prefix="/service-tickets")

    @app.get("/")
    @app.get("/health")
    def health():
        return jsonify({
            "ok": True,
            "service": "mechanic_shop_api",
            "try": [
                "/customers",
                "/mechanics",
                "/service-tickets"
            ]
        })

    @app.get("/favicon.ico")
    def favicon():
        return ("", 204)

    with app.app_context():
        db.create_all()

    return app
