from flask import Blueprint
from .routes import *  # noqa: F401

mechanics_bp = Blueprint("mechanics", __name__)
