from flask import request, jsonify
from . import api
from models import db, Technician
from schemas import TechnicianSchema

tech_schema = TechnicianSchema()
techs_schema = TechnicianSchema(many=True)

@api.get("/technicians")
def list_techs():
    q = Technician.query.all()
    return techs_schema.jsonify(q)

@api.post("/technicians")
def create_tech():
    data = request.get_json() or {}
    t = Technician(
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data.get("email"),
        phone=data.get("phone"),
        active=data.get("active", True),
    )
    db.session.add(t)
    db.session.commit()
    return tech_schema.jsonify(t), 201

@api.get("/technicians/<int:tid>")
def get_tech(tid):
    t = Technician.query.get_or_404(tid)
    return tech_schema.jsonify(t)

@api.put("/technicians/<int:tid>")
@api.patch("/technicians/<int:tid>")
def update_tech(tid):
    t = Technician.query.get_or_404(tid)
    data = request.get_json() or {}
    for f in ["first_name", "last_name", "email", "phone", "active"]:
        if f in data:
            setattr(t, f, data[f])
    db.session.commit()
    return tech_schema.jsonify(t)

@api.delete("/technicians/<int:tid>")
def delete_tech(tid):
    t = Technician.query.get_or_404(tid)
    db.session.delete(t)
    db.session.commit()
    return jsonify({"deleted": True})
