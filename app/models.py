from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email= Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(100), nullable=True)
    phone = Column(String(20), nullable=True)
    role = Column(String(20), nullable=False, default="patient")
    hashed_password = Column(String, nullable=False)

    patients = relationship("Patient", back_populates="owner")


class Patient(Base):
   __tablename__ = "patients"

   id = Column(Integer, primary_key=True, index=True)
   name = Column(String(100), nullable=False)
   age = Column(Integer, nullable=False)
   condition = Column(String(200), nullable=True)

   owner_id = Column(Integer, ForeignKey("users.id"))
   owner = relationship("User", back_populates="patients")
