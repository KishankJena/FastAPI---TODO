from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from backend.app.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    todos = relationship("Todo", back_populates="owner")
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String, nullable=False)