from flask_marshmallow import Marshmallow
from marshmallow import fields
from models import Customer, Vehicle, Technician, ServiceItem, WorkOrder, WorkOrderLine, Payment

ma = Marshmallow()

class CustomerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        include_relationships = True
        load_instance = True

class VehicleSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Vehicle
        include_fk = True
        load_instance = True

class TechnicianSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Technician
        load_instance = True

class ServiceItemSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ServiceItem
        load_instance = True

class WorkOrderLineSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = WorkOrderLine
        include_fk = True
        load_instance = True

class PaymentSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Payment
        include_fk = True
        load_instance = True

class WorkOrderSchema(ma.SQLAlchemyAutoSchema):
    lines = fields.List(fields.Nested(WorkOrderLineSchema))
    payments = fields.List(fields.Nested(PaymentSchema))
    class Meta:
        model = WorkOrder
        include_fk = True
        include_relationships = True
        load_instance = True
