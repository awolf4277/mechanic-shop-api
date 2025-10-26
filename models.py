from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class WorkOrderStatus:
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CLOSED = "CLOSED"

class LineType:
    SERVICE = "SERVICE"
    PART = "PART"

class Customer(db.Model):
    __tablename__ = "customers"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(40))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    vehicles = db.relationship("Vehicle", backref="customer", cascade="all, delete-orphan")
    work_orders = db.relationship("WorkOrder", backref="customer")

class Vehicle(db.Model):
    __tablename__ = "vehicles"
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    vin = db.Column(db.String(32), unique=True, nullable=False)
    year = db.Column(db.Integer)
    make = db.Column(db.String(80))
    model = db.Column(db.String(80))

    work_orders = db.relationship("WorkOrder", backref="vehicle")

class Technician(db.Model):
    __tablename__ = "technicians"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(40))
    active = db.Column(db.Boolean, default=True)

    work_orders = db.relationship("WorkOrder", backref="technician")

class ServiceItem(db.Model):
    __tablename__ = "service_items"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(40), unique=True, nullable=False)
    description = db.Column(db.String(255), nullable=False)
    default_hours = db.Column(db.Float, default=1.0)
    hourly_rate = db.Column(db.Float, default=100.0)

class WorkOrder(db.Model):
    __tablename__ = "work_orders"
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicles.id"), nullable=False)
    technician_id = db.Column(db.Integer, db.ForeignKey("technicians.id"))
    status = db.Column(db.String(20), default=WorkOrderStatus.OPEN, index=True)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    lines = db.relationship("WorkOrderLine", backref="work_order", cascade="all, delete-orphan")
    payments = db.relationship("Payment", backref="work_order", cascade="all, delete-orphan")

    subtotal = db.Column(db.Float, default=0.0)
    tax_total = db.Column(db.Float, default=0.0)
    total = db.Column(db.Float, default=0.0)
    balance_due = db.Column(db.Float, default=0.0)

    def recompute_totals(self, tax_rate=0.07):
        sub = 0.0
        tax = 0.0
        for line in self.lines:
            line_total = line.qty * line.unit_price
            sub += line_total
            if line.taxable:
                tax += line_total * tax_rate
        self.subtotal = round(sub, 2)
        self.tax_total = round(tax, 2)
        self.total = round(self.subtotal + self.tax_total, 2)
        paid = sum(p.amount for p in self.payments)
        self.balance_due = round(self.total - paid, 2)

class WorkOrderLine(db.Model):
    __tablename__ = "work_order_lines"
    id = db.Column(db.Integer, primary_key=True)
    work_order_id = db.Column(db.Integer, db.ForeignKey("work_orders.id"), nullable=False)
    line_type = db.Column(db.String(10), default=LineType.SERVICE)
    description = db.Column(db.String(255), nullable=False)
    qty = db.Column(db.Float, default=1.0)
    unit_price = db.Column(db.Float, default=0.0)
    taxable = db.Column(db.Boolean, default=True)

class Payment(db.Model):
    __tablename__ = "payments"
    id = db.Column(db.Integer, primary_key=True)
    work_order_id = db.Column(db.Integer, db.ForeignKey("work_orders.id"), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    method = db.Column(db.String(40), default="CASH")  # CASH, CARD, ACH, etc.
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
