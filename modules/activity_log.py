#!/usr/bin/env python3
"""
Admin module
"""

from modules.base import Base, DB_base
from sqlalchemy import Column, String, Integer, Numeric, ForeignKey, Text


class Activity(Base, DB_base):
    """
    user class which inherite from Base and db_base
    """
    __tablename__ = "activity_logs"

    user_name = Column(String(255))
    role = Column(String(225))
    location = Column(Text)
    token = Column(Text)

