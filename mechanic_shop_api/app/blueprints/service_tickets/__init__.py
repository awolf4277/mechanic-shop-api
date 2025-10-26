from flask import Blueprint
from .routes import *  # noqa: F401

service_tickets_bp = Blueprint("service_tickets", __name__)
