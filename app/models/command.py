from sqlalchemy import Column, Integer, String, BigInteger, Text, TIMESTAMP
from datetime import datetime
from app.db.base import Base


class HesCommandRequest(Base):
    __tablename__ = "hes_command_request"

    id = Column(Integer, primary_key=True, index=True)
    meter_no = Column(String(50), nullable=False)
    command_type = Column(Integer, nullable=False)
    command_value = Column(Text)
    request_id = Column(BigInteger, unique=True, nullable=False)
    status = Column(String(20), default="SUCCESS")
    created_at = Column(TIMESTAMP, default=datetime.utcnow)