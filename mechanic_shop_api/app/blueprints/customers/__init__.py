from flask import Blueprint
from .routes import *  # noqa: F401

customers_bp = Blueprint("customers", __name__)
