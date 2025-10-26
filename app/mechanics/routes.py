from flask import request, jsonify
from . import bp
from ..extensions import db
from ..models import Mechanic
from .schemas import MechanicSchema

mech_schema = MechanicSchema()
mechs_schema = MechanicSchema(many=True)

@bp.post("/")
def create_mechanic():
    data = request.get_json() or {}
    m = Mechanic(
        first_name=data.get("first_name"),
        last_name=data.get("last_name"),
        email=data.get("email"),
        phone=data.get("phone"),
        active=data.get("active", True),
    )
    db.session.add(m)
    db.session.commit()
    return mech_schema.jsonify(m), 201

@bp.get("/")
def list_mechanics():
    q = Mechanic.query.all()
    return mechs_schema.jsonify(q)

@bp.put("/<int:id>")
def update_mechanic(id):
    m = Mechanic.query.get_or_404(id)
    data = request.get_json() or {}
    for f in ["first_name", "last_name", "email", "phone", "active"]:
        if f in data:
            setattr(m, f, data[f])
    db.session.commit()
    return mech_schema.jsonify(m)

@bp.delete("/<int:id>")
def delete_mechanic(id):
    m = Mechanic.query.get_or_404(id)
    db.session.delete(m)
    db.session.commit()
    return jsonify({"deleted": True})
