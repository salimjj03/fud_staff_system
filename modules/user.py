#!/usr/bin/env python3
"""
User module
"""
from flask import jsonify
from uuid import uuid4
from modules.base import Base, DB_base
from sqlalchemy import Column, String, Integer, Float, Numeric, ForeignKey, Text, Boolean
import requests
import json



class User(Base, DB_base):
    """
    user class which inherite from Base and db_base
    """
    __tablename__ = "users"

    email = Column(String(255), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(225), default="user", nullable=False)
    is_active = Column(Boolean, default=True)


    def get_role_name(self):
        """

        """

        from modules import storage

        role = storage.find_obj_by_key("Role", **{"role": self.role})
        return role.role_name.lower()


class Role(Base, DB_base):
    __tablename__ = "roles"

    role_name = Column(String(50), nullable=False, unique=True)  # e.g., 'owner', 'admin', 'staff'
    role = Column(Integer, nullable=False, unique=True)
    description = Column(Text)

