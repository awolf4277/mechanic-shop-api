from flask import request, jsonify, Blueprint
from ...extensions import db
from ...models import Customer
from .schemas import CustomerSchema

customers_bp = Blueprint("customers", __name__)

customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

@customers_bp.post("/")
def create_customer():
    data = request.get_json() or {}
    errors = customer_schema.validate(data)
    if errors:
        return {"errors": errors}, 400
    customer = Customer(**data)
    db.session.add(customer)
    db.session.commit()
    return customer_schema.dump(customer), 201

@customers_bp.get("/")
def list_customers():
    customers = Customer.query.all()
    return customers_schema.dump(customers), 200
