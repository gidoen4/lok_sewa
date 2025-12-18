from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import relationship
from backend.database import Base
import enum

class Roles(enum.Enum):
    admin = "admin"
    user = "user"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(Roles), default=Roles.user)

    exam_forms = relationship("ExamForm", back_populates="user")
    results = relationship("Result", back_populates="user")
