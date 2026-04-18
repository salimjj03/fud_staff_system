#!/usr/bin/env python3
"""
base module
"""
from operator import index

from sqlalchemy import Column, String, DateTime, Integer, ForeignKey
from sqlalchemy.orm import declarative_base
from uuid import uuid4
from datetime import datetime, timedelta
import bcrypt
import base64
import json
from flask_jwt_extended import get_jwt, verify_jwt_in_request


DB_base = declarative_base()
time = "%Y-%m-%dT%H:%M:%S.%f"


class Base:
    """
    The base class that will be inherited by all classes
    """

    id = Column(String(60), primary_key=True, nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)

    def __init__(self, **kwargs):
        """
        the constructor class
        """

        self.id = str(uuid4())
        self.created_at = datetime.utcnow() + timedelta(hours=1)
        self.updated_at = datetime.utcnow() + timedelta(hours=1)
        if kwargs:
            for key, value in kwargs.items():
                setattr(self, key, value)
        if self.__class__.__name__ == "Admin" or self.__class__.__name__ == "User":
            self.password = self.encrypt_password(self.password)


    def all(self):
        """

        :return:
        """

        from modules import storage
        return storage.all(self.__class__.__name__)


    def to_dict(self):
        """
        :return: dictionary representation
        of object
        """

        from modules.user import User

        dic = self.__dict__.copy()
        if "_sa_instance_state" in dic:
            del dic["_sa_instance_state"]

        if "password" in dic:
            del dic["password"]

        # if "created_at" in dic:
        #     dic["created_at"] = dic["created_at"].strftime(time)
        #
        # if "updated_at" in dic:
        #     dic["updated_at"] = dic["updated_at"].strftime(time)


        return dic

    def __str__(self):
        """
        :return: string representation of obj
        """

        dic = self.to_dict()
        return "{}".format(dic)

    @staticmethod
    def percent(amount, discount):
        """

        """

        return (int(amount) * int(discount)) / 100

    def save(self):
        """

        :return:
        """

        from modules import storage

        storage.save(self)

    @staticmethod
    def encord_str(string):
        """

        :param string
        :return:
        """
        b_string = string.encode("utf-8")
        base64_str = base64.b64encode(b_string)
        return base64_str

    @staticmethod
    def decord_str(string):
        """

        :param string
        :return:
        """
        b_string = string.encode("utf-8")
        base64_str = base64.b64decode(b_string)
        return base64_str


    def encrypt_password(self, password):
        users = ["User"]
        if self.__class__.__name__ not in users:
            return None

        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


    def check_password(self, password):
        users = ["User"]
        if self.__class__.__name__ not in users:
            return None

        if not self.password:
            return False

        return bcrypt.checkpw(
            password.encode("utf-8"),
            self.password.encode("utf-8")
        )


    def update(self, **kwargs):
        """

        :param kwargs:
        :return:
        """

        from modules import storage

        if len(kwargs) == 1:
            key = next(iter(kwargs))
            setattr(self, key, kwargs.get(key))
            self.updated_at = datetime.utcnow()

            storage.commit()

        if len(kwargs) > 1:
            for key, value in kwargs.items():
                # if value is not None and value != "":
                setattr(self, key, value)

            self.updated_at = datetime.utcnow()
            storage.commit()

    def delete(self):
        """

        :return:
        """
        from modules import storage

        storage.delete(self)
        return True

    @classmethod
    def role_validation(cls, role):
        """

        """

        verify_jwt_in_request()
        claims = get_jwt()
        user_role = claims.get("role")
        business_id = user_role.split("_")[1]
        if "{}_{}".format(role, business_id) == user_role:
            return True
        return False

    @classmethod
    def get_role(cls):
        """

        """

        verify_jwt_in_request()
        claims = get_jwt()
        user_role = claims.get("role")
        return user_role
