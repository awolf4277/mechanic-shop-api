from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from ...models import Customer
from ...extensions import db

class CustomerSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        sqla_session = db.session
        include_fk = True
        load_instance = True
