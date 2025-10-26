from flask import request, jsonify, Blueprint
from ...extensions import db
from ...models import ServiceTicket, Mechanic, Customer
from .schemas import ServiceTicketSchema

service_tickets_bp = Blueprint("service_tickets", __name__)
ticket_schema = ServiceTicketSchema()
tickets_schema = ServiceTicketSchema(many=True)

@service_tickets_bp.post("/")
def create_ticket():
    data = request.get_json() or {}
    # Validate minimal required fields via schema
    errors = ticket_schema.validate(data)
    if errors:
        return {"errors": errors}, 400
    ticket = ServiceTicket(
        customer_id=data["customer_id"],
        vehicle_make=data["vehicle_make"],
        vehicle_model=data["vehicle_model"],
        issue_description=data["issue_description"],
        status=data.get("status", "open"),
    )
    db.session.add(ticket)
    db.session.commit()
    return ticket_schema.dump(ticket), 201

@service_tickets_bp.put("/<int:ticket_id>/assign-mechanic/<int:mechanic_id>")
def assign_mechanic(ticket_id, mechanic_id):
    ticket = ServiceTicket.query.get_or_404(ticket_id)
    mech = Mechanic.query.get_or_404(mechanic_id)
    if mech not in ticket.mechanics:
        ticket.mechanics.append(mech)
        db.session.commit()
    return ticket_schema.dump(ticket), 200

@service_tickets_bp.put("/<int:ticket_id>/remove-mechanic/<int:mechanic_id>")
def remove_mechanic(ticket_id, mechanic_id):
    ticket = ServiceTicket.query.get_or_404(ticket_id)
    mech = Mechanic.query.get_or_404(mechanic_id)
    if mech in ticket.mechanics:
        ticket.mechanics.remove(mech)
        db.session.commit()
    return ticket_schema.dump(ticket), 200

@service_tickets_bp.get("/")
def list_tickets():
    tickets = ServiceTicket.query.all()
    return tickets_schema.dump(tickets), 200
