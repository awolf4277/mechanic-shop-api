from flask import Flask, jsonify
from models import db
from schemas import ma
from routes import api
import config

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = config.SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = config.SECRET_KEY

# Init extensions
db.init_app(app)
ma.init_app(app)

# Blueprints
app.register_blueprint(api, url_prefix="/api")

@app.get("/")
@app.get("/health")
def health():
    return jsonify({
        "ok": True,
        "service": "mechanic_shop_api",
        "try": [
            "/api/customers",
            "/api/vehicles",
            "/api/technicians",
            "/api/services",
            "/api/work_orders"
        ]
    })

# Silence browser favicon requests (keeps logs clean)
@app.get("/favicon.ico")
def favicon():
    # Return an empty 204 No Content instead of a 404
    return ("", 204)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="127.0.0.1", port=config.PORT, debug=True)

