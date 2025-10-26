from flask import request, jsonify
from . import bp
from ..extensions import db
from ..models import Customer
from .schemas import CustomerSchema

customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

@bp.post("/")
def create_customer():
    data = request.get_json() or {}
    c = Customer(
        first_name=data.get("first_name"),
        last_name=data.get("last_name"),
        email=data.get("email"),
        phone=data.get("phone"),
    )
    db.session.add(c)
    db.session.commit()
    return customer_schema.jsonify(c), 201

@bp.get("/")
def list_customers():
    q = Customer.query.order_by(Customer.created_at.desc()).all()
    return customers_schema.jsonify(q)

@bp.get("/<int:id>")
def get_customer(id):
    c = Customer.query.get_or_404(id)
    return customer_schema.jsonify(c)

@bp.put("/<int:id>")
def update_customer(id):
    c = Customer.query.get_or_404(id)
    data = request.get_json() or {}
    for f in ["first_name", "last_name", "email", "phone"]:
        if f in data:
            setattr(c, f, data[f])
    db.session.commit()
    return customer_schema.jsonify(c)

@bp.delete("/<int:id>")
def delete_customer(id):
    c = Customer.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    return jsonify({"deleted": True})
