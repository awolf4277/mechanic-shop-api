from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from ...models import Mechanic
from ...extensions import db

class MechanicSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Mechanic
        sqla_session = db.session
        load_instance = True
