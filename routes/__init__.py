from flask import Blueprint
api = Blueprint("api", __name__)

from . import customers, vehicles, technicians, services, work_orders, payments  # noqa: E402,F401
