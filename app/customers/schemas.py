from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from ..models import Customer

class CustomerSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        include_relationships = False
        load_instance = True
