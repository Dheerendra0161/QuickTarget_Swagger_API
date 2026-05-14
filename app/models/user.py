from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP
from datetime import datetime
from app.db.base import Base


class User(Base):
    __tablename__ = "hes_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)