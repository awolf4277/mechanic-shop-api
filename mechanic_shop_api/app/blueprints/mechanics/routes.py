from flask import request, jsonify, Blueprint
from ...extensions import db
from ...models import Mechanic
from .schemas import MechanicSchema

mechanics_bp = Blueprint("mechanics", __name__)
mechanic_schema = MechanicSchema()
mechanics_schema = MechanicSchema(many=True)

@mechanics_bp.post("/")
def create_mechanic():
    data = request.get_json() or {}
    errors = mechanic_schema.validate(data)
    if errors:
        return {"errors": errors}, 400
    mech = Mechanic(**data)
    db.session.add(mech)
    db.session.commit()
    return mechanic_schema.dump(mech), 201

@mechanics_bp.get("/")
def get_mechanics():
    mechs = Mechanic.query.all()
    return mechanics_schema.dump(mechs), 200

@mechanics_bp.put("/<int:id>")
def update_mechanic(id):
    mech = Mechanic.query.get_or_404(id)
    data = request.get_json() or {}
    errors = mechanic_schema.validate(data, partial=True)
    if errors:
        return {"errors": errors}, 400
    for k, v in data.items():
        setattr(mech, k, v)
    db.session.commit()
    return mechanic_schema.dump(mech), 200

@mechanics_bp.delete("/<int:id>")
def delete_mechanic(id):
    mech = Mechanic.query.get_or_404(id)
    db.session.delete(mech)
    db.session.commit()
    return {"message": f"Mechanic {id} deleted"}, 200
