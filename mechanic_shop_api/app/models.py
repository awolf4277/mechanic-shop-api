from datetime import datetime
from .extensions import db

# Association table for many-to-many between ServiceTicket and Mechanic
service_ticket_mechanics = db.Table(
    "service_ticket_mechanics",
    db.Column("ticket_id", db.Integer, db.ForeignKey("service_tickets.id"), primary_key=True),
    db.Column("mechanic_id", db.Integer, db.ForeignKey("mechanics.id"), primary_key=True),
)

class Customer(db.Model):
    __tablename__ = "customers"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(40))
    tickets = db.relationship("ServiceTicket", back_populates="customer", cascade="all, delete-orphan")

class Mechanic(db.Model):
    __tablename__ = "mechanics"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    specialty = db.Column(db.String(120))
    # reverse relationship via secondary is defined in ServiceTicket.mechanics

class ServiceTicket(db.Model):
    __tablename__ = "service_tickets"
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    vehicle_make = db.Column(db.String(80), nullable=False)
    vehicle_model = db.Column(db.String(80), nullable=False)
    issue_description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(40), default="open")  # open, in_progress, closed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    customer = db.relationship("Customer", back_populates="tickets")
    mechanics = db.relationship(
        "Mechanic",
        secondary=service_ticket_mechanics,
        backref=db.backref("tickets", lazy="dynamic"),
        lazy="joined",
    )
