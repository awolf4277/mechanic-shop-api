from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from marshmallow import fields
from ...models import ServiceTicket, Mechanic, Customer
from ...extensions import db

class MechanicNested(SQLAlchemyAutoSchema):
    class Meta:
        model = Mechanic
        include_fk = True
        load_instance = True
        sqla_session = db.session
        fields = ("id", "first_name", "last_name", "specialty")

class CustomerNested(SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        include_fk = True
        load_instance = True
        sqla_session = db.session
        fields = ("id", "name", "email", "phone")

class ServiceTicketSchema(SQLAlchemyAutoSchema):
    customer = fields.Nested(CustomerNested, dump_only=True)
    mechanics = fields.Nested(MechanicNested, many=True, dump_only=True)

    class Meta:
        model = ServiceTicket
        include_fk = True
        load_instance = True
        sqla_session = db.session
        fields = (
            "id",
            "customer_id",
            "vehicle_make",
            "vehicle_model",
            "issue_description",
            "status",
            "created_at",
            "customer",
            "mechanics",
        )

    # Minimal validation for required fields on create
    def load(self, data, *args, **kwargs):
        required = ["customer_id", "vehicle_make", "vehicle_model", "issue_description"]
        missing = [k for k in required if k not in data or data[k] in (None, "")]
        if missing:
            from marshmallow import ValidationError
            raise ValidationError({k: ["Missing data for required field."] for k in missing})
        return super().load(data, *args, **kwargs)
