from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from marshmallow import fields
from ..models import ServiceTicket, Mechanic

class MechanicBriefSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Mechanic
        load_instance = True
        exclude = ("tickets",)

class ServiceTicketSchema(SQLAlchemyAutoSchema):
    mechanics = fields.List(fields.Nested(MechanicBriefSchema))
    class Meta:
        model = ServiceTicket
        include_relationships = True
        load_instance = True
