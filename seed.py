# seed.py (factory pattern)
from app import create_app
from app.extensions import db
from app.models import Customer, Mechanic, ServiceTicket

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    # Customers
    c1 = Customer(first_name="Alice", last_name="Driver", email="alice@example.com", phone="555-1111")
    c2 = Customer(first_name="Bob", last_name="Rider", email="bob@example.com", phone="555-2222")
    db.session.add_all([c1, c2])

    # Mechanics
    m1 = Mechanic(first_name="Ava", last_name="Axle", email="ava@shop.com")
    m2 = Mechanic(first_name="Nate", last_name="Nut", email="nate@shop.com")
    db.session.add_all([m1, m2])

    # Tickets
    t1 = ServiceTicket(title="Oil change", description="Routine maintenance")
    t2 = ServiceTicket(title="Brake squeal", description="Customer reports squeaking")
    db.session.add_all([t1, t2])
    db.session.commit()

    # Assign Ava to ticket 2
    t2.mechanics.append(m1)
    db.session.commit()

print("Seed complete.")
