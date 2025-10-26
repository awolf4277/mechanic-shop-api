from flask import request, jsonify
from . import api
from models import db, Vehicle
from schemas import VehicleSchema

vehicle_schema = VehicleSchema()
vehicles_schema = VehicleSchema(many=True)

@api.get("/vehicles")
def list_vehicles():
    q = Vehicle.query.all()
    return vehicles_schema.jsonify(q)

@api.post("/vehicles")
def create_vehicle():
    data = request.get_json() or {}
    v = Vehicle(
        customer_id=data["customer_id"],
        vin=data["vin"],
        year=data.get("year"),
        make=data.get("make"),
        model=data.get("model"),
    )
    db.session.add(v)
    db.session.commit()
    return vehicle_schema.jsonify(v), 201

@api.get("/vehicles/<int:vid>")
def get_vehicle(vid):
    v = Vehicle.query.get_or_404(vid)
    return vehicle_schema.jsonify(v)

@api.put("/vehicles/<int:vid>")
@api.patch("/vehicles/<int:vid>")
def update_vehicle(vid):
    v = Vehicle.query.get_or_404(vid)
    data = request.get_json() or {}
    for f in ["customer_id", "vin", "year", "make", "model"]:
        if f in data:
            setattr(v, f, data[f])
    db.session.commit()
    return vehicle_schema.jsonify(v)

@api.delete("/vehicles/<int:vid>")
def delete_vehicle(vid):
    v = Vehicle.query.get_or_404(vid)
    db.session.delete(v)
    db.session.commit()
    return jsonify({"deleted": True})
