from app import create_app
from app.extensions import db
from app.models import Customer, Mechanic, ServiceTicket

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    # Customers
    alice = Customer(name="Alice Johnson", email="alice@example.com", phone="555-1111")
    bob = Customer(name="Bob Smith", email="bob@example.com", phone="555-2222")
    db.session.add_all([alice, bob])
    db.session.commit()

    # Mechanics
    m1 = Mechanic(first_name="Maya", last_name="Lopez", specialty="Engines")
    m2 = Mechanic(first_name="Ravi", last_name="Patel", specialty="Electrical")
    db.session.add_all([m1, m2])
    db.session.commit()

    # Tickets
    t1 = ServiceTicket(customer_id=alice.id, vehicle_make="Honda", vehicle_model="Civic", issue_description="Oil leak", status="open")
    t2 = ServiceTicket(customer_id=bob.id, vehicle_make="Toyota", vehicle_model="Camry", issue_description="Battery drain", status="open")
    db.session.add_all([t1, t2])
    db.session.commit()

    # Assign mechanics
    t1.mechanics.append(m1)
    t2.mechanics.extend([m1, m2])
    db.session.commit()

    print("Seed complete.")
