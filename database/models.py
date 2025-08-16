from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class NotificationLog(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    channel = Column(String)
    status = Column(String)  # "delivered"|"failed"
    timestamp = Column(DateTime)