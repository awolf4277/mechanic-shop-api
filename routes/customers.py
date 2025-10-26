from flask import request, jsonify
from . import api
from models import db, Customer
from schemas import CustomerSchema

customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

@api.get("/customers")
def list_customers():
    q = Customer.query.order_by(Customer.created_at.desc()).all()
    return customers_schema.jsonify(q)

@api.post("/customers")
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

@api.get("/customers/<int:cid>")
def get_customer(cid):
    c = Customer.query.get_or_404(cid)
    return customer_schema.jsonify(c)

@api.put("/customers/<int:cid>")
@api.patch("/customers/<int:cid>")
def update_customer(cid):
    c = Customer.query.get_or_404(cid)
    data = request.get_json() or {}
    for f in ["first_name", "last_name", "email", "phone"]:
        if f in data:
            setattr(c, f, data[f])
    db.session.commit()
    return customer_schema.jsonify(c)

@api.delete("/customers/<int:cid>")
def delete_customer(cid):
    c = Customer.query.get_or_404(cid)
    db.session.delete(c)
    db.session.commit()
    return jsonify({"deleted": True})
