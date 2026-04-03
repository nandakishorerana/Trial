from sqlalchemy import Boolean, Column, Integer, String, Float, ForeignKey, Text
from app.database import Base
from sqlalchemy.sql import func
from sqlalchemy import DateTime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="patient")  # 👈 IMPORTANT
    specialty = Column(String, nullable=True)
    is_verified = Column(Boolean, default=False)