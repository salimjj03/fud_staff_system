#!/usr/bin/env python3
"""

"""

from api.v1.views import app_view
from flask import jsonify, request
from modules.user import User
from modules.engine.db import Db
from flask_jwt_extended import jwt_required, get_jwt_identity
import uuid
from sqlalchemy import desc


pass