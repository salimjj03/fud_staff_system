#!/usr/bin/env python3
"""

"""

from  flask import Blueprint

app_view = Blueprint("app_view", __name__, url_prefix="/api/v1/")
api_view = Blueprint("api_view", __name__, url_prefix="/v2/")

from api.v1.views.user import *
