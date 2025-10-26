from flask import request, jsonify
from . import bp
from ..extensions import db
from ..models import ServiceTicket, Mechanic
from .schemas import ServiceTicketSchema

ticket_schema = ServiceTicketSchema()
tickets_schema = ServiceTicketSchema(many=True)

@bp.post("/")
def create_ticket():
    data = request.get_json() or {}
    t = ServiceTicket(
        title=data["title"],
        description=data.get("description"),
        status=data.get("status", "OPEN"),
    )
    db.session.add(t)
    db.session.commit()
    return ticket_schema.jsonify(t), 201

@bp.put("/<int:ticket_id>/assign-mechanic/<int:mechanic_id>")
def assign_mechanic(ticket_id, mechanic_id):
    t = ServiceTicket.query.get_or_404(ticket_id)
    m = Mechanic.query.get_or_404(mechanic_id)
    if m not in t.mechanics:
        t.mechanics.append(m)
        db.session.commit()
    return ticket_schema.jsonify(t)

@bp.put("/<int:ticket_id>/remove-mechanic/<int:mechanic_id>")
def remove_mechanic(ticket_id, mechanic_id):
    t = ServiceTicket.query.get_or_404(ticket_id)
    m = Mechanic.query.get_or_404(mechanic_id)
    if m in t.mechanics:
        t.mechanics.remove(m)
        db.session.commit()
    return ticket_schema.jsonify(t)

@bp.get("/")
def list_tickets():
    q = ServiceTicket.query.order_by(ServiceTicket.created_at.desc()).all()
    return tickets_schema.jsonify(q)
