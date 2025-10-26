# Mechanic Shop API — Factory Pattern + Blueprints (Customers + Mechanics + Service Tickets)

Implements **Application Factory Pattern** with Blueprints for **customers**, **mechanics**, and **service_tickets** — each has `__init__.py`, `routes.py`, and `schemas.py` — and all are registered with plural URL prefixes.

## Run (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python run.py
```
Open: http://127.0.0.1:5001/health

## Seed sample data
```powershell
python seed.py
```

## Endpoints

### Customers (`/customers`)
- **POST /** — create customer
- **GET /** — list customers
- **GET /<id>** — get customer by id
- **PUT /<id>** — update customer
- **DELETE /<id>** — delete customer

### Mechanics (`/mechanics`)
- **POST /** — create mechanic
- **GET /** — list mechanics
- **PUT /<id>** — update mechanic
- **DELETE /<id>** — delete mechanic

### Service Tickets (`/service-tickets`)
- **POST /** — create service ticket
- **PUT /<ticket_id>/assign-mechanic/<mechanic_id>** — add relation
- **PUT /<ticket_id>/remove-mechanic/<mechanic_id>** — remove relation
- **GET /** — list service tickets

## Notes
- Favicon route returns 204 to keep logs clean.
- SQLite by default; set `MYSQL_URL` in `.env` to use MySQL.
