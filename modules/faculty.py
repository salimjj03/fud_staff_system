#!/usr/bin/env python3
"""
User module
"""
from flask import jsonify
from uuid import uuid4
from modules.base import Base, DB_base
from sqlalchemy import Column, String, Integer, Float, Numeric, ForeignKey, Text, Boolean, Date
import requests
import json


class Faculty(Base, DB_base):
    """
    Faculty table
    """
    __tablename__ = "faculties"

    name = Column(String(255), unique=True, nullable=False)
    code = Column(String(50), unique=True, nullable=True)
    description = Column(Text, nullable=True)


class Department(Base, DB_base):
    """
    Department table
    """
    __tablename__ = "departments"

    name = Column(String(255), unique=True, nullable=False)
    code = Column(String(50), unique=True, nullable=True)
    faculty_id = Column(String(60), ForeignKey("faculties.id"), nullable=False)
    description = Column(Text, nullable=True)


class Staff(Base, DB_base):
    """
    Staff table
    """
    __tablename__ = "staff"


    user_id = Column(String(60), ForeignKey("users.id"), nullable=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=True)
    phone = Column(String(50), unique=True, nullable=True)
    gender = Column(String(20), nullable=True)
    rank = Column(String(100), nullable=True)
    position = Column(String(100), nullable=True)
    faculty_id = Column(String(60), ForeignKey("faculties.id"), nullable=True)
    department_id = Column(String(60), ForeignKey("departments.id"), nullable=True)
    employment_date = Column(Date, nullable=True)
    status = Column(String(50), nullable=True)
