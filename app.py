#!/usr/env python3
"""

"""

from flask import  Flask, jsonify, request, g
from api.v1.views import app_view
from api.v1.views import api_view
from modules.engine.db import Db
from modules.user import User
from flask_cors import CORS
from flask_jwt_extended import  JWTManager, create_access_token, jwt_required, get_jwt_identity
from datetime import timedelta
from modules.activity_log import Activity
from modules import storage
import json
# import redis
# from flask_limiter import Limiter
# from flask_limiter.util import get_remote_address


app = Flask(__name__)
app.secret_key = "00000kkjhfadbkb_@mnsZmbbmsdmbnmbdsmbbnmbdfsmbdfb"
app.config["JWT_SECRET_KEY"] = "dbdjbhdabn4Mdmbd@__()mdmm"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(days=5)
jwl = JWTManager(app)
app.register_blueprint(app_view)
app.register_blueprint(api_view)
CORS(app)
#cors = CORS(app, resources={r"/*": {"origins": "*"}})

# redis_client = redis.StrictRedis(host='localhost', port=6379, db=0, decode_responses=True)

# Secure Headers Middleware
# app.config["RATELIMIT_STORAGE_URL"] = "redis://localhost:6379"  # Change to your Redis URL if needed

# limiter = Limiter(key_func=get_remote_address, storage_uri=app.config["RATELIMIT_STORAGE_URL"])
# limiter.init_app(app) 

@app.after_request
def secure_headers(response):
    # 1. Enforce HTTPS with HSTS (Strict Transport Security)
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

    # 2. Prevent Cross-Site Scripting (XSS)
    response.headers["X-XSS-Protection"] = "1; mode=block"

    # 3. Prevent Clickjacking (Disallow embedding in iframes)
    response.headers["X-Frame-Options"] = "DENY"

    # 4. Restrict Content Sources (Content Security Policy)
    response.headers["Content-Security-Policy"] = "default-src 'self'"

    # 5. Remove Server Information (Prevents revealing backend details)
    response.headers["Server"] = "Secure API"
    return response

@app.before_request
def before_request():
    """
    this function will be run befor each request
    """

    if request.method == "OPTIONS":
        return "", 200
    roles = storage.all("Role")
    print(roles)
    if roles is None:
        return jsonify({"status": False, "message": "No available roles"}), 405
    for role in roles:
        print("/api/v1/{}".format(role.role_name.lower()))
        if request.path.startswith("/api/v1/{}".format(role.role_name.lower())):
            if User.role_validation(role.role) is False:

                return jsonify({"status": False, "message": "Not allowed"}), 405


@app.before_request
def verify_api_request():
    # print(redis.__version__)
    if request.path.startswith("/v2"):
        authorization = request.headers.get("Authorization")
        if authorization is None:
            return jsonify({"status": False, "message": "missing authorization"}), 401

        parts = authorization.split(" ")
        if len(parts) != 2 or parts[0] != "Bearer":
            return jsonify({"status": False, "message": "Invalid authorization"}), 401
        token = parts[1]
        user = Db.db_session.query(User).filter_by(auth_token=token).first()
        if user is None:
            return jsonify({"status": False, "message": "Invalid Token"}), 401
        g.user = user


@app.route("/", strict_slashes=False)
#@jwt_required()
def home():
    """

    :return:
    """

    return jsonify({"home": "Welcome to API"})



@app.route('/api/v1/add_admin', methods=['POST'])
def add_admin():
    """
    this route use POST method to upload
    files to the application
    """



    if request.method == "POST":
        """
        """

        data = request.get_json()

        if data is None:
            return jsonify({"status": False, "message": "Empty request"}), 402

        email = data.get("email")
        if email is None or email.strip() == "":
            return jsonify({"status": False, "message": "Email is empty."}), 402

        password = data.get("password")
        if password is None or password.strip() == "":
            return jsonify({"status": False, "message": "Password is empty"}), 402

        user = storage.find_obj_by_key("User", **{"email": email})

        if user is not None:
            return jsonify({"status": False, "message": "email exist"}), 402

        try:
            new_user = User(**{
                "email": email,
                "role": 0,
                "password": password,
                "is_active": 1
            })

            new_user.save()

            return jsonify({"status": True, "message": "Admin registration successfully"}), 201
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/v1/login", methods=["POST"], strict_slashes=False)
def login():
    """

    :return:
    """
    if request.method == "POST":
        data = request.get_json()
        email = data.get("email")
        if email is None or email.strip() == "":
            return jsonify({"status": False, "message": "missing email number"}), 400

        password = data.get("password")
        if password is None or password.strip() == "":
            return jsonify({"status": False, "message": "password is missing"}), 400

        user = storage.find_obj_by_key(
            "User",
            **{
                "email": email,
                "is_active": True
            })
        if user is None:
            return jsonify({"status": False, "message": "No user found"}), 400
        else:
            print("passs", user.password)
            if user.check_password(data.get("password")):
                user.token = create_access_token(
                    identity=email,
                    additional_claims={"role": "{}_{}".format(user.role, user.id)})
                user.path = user.get_role_name()

                if user.get_role_name() == "user":
                    pass
                    # business_t = storage.find_obj_by_key("Business", **{"id": user.business_id})
                    # get_account = business_t.create_ot_pay()
                    # get_monnify = business_t.account_reserve()
                res = user.to_dict()
                return jsonify(res), 200
            else:
                return jsonify({"status": False, "message": "Invalid password"}), 401

@app.teardown_appcontext
def shutdown_session(exception=None):
    """

    """
    storage.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
