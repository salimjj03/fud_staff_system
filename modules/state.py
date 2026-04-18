
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from modules.base import Base, DB_base


class State(Base, DB_base):
    __tablename__ = "states"
    name = Column(String(255), nullable=False)

    lgs = relationship("LGA", back_populates="state", cascade="all, delete-orphan")

class LGA(Base, DB_base):
    __tablename__ = "lgas"

    state_id = Column(String(45), ForeignKey("states.id"))
    name = Column(String(255), nullable=False)

    state = relationship("State", back_populates="lgs")