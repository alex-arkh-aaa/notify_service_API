from sqlalchemy.orm import Session
from .models import NotificationLog
from datetime import datetime

def log_notification(db: Session, user_id: int, channel: str, status: str):
    db.add(NotificationLog(
        user_id=user_id,
        channel=channel,
        status=status,
        timestamp=datetime.utcnow()
    ))
    db.commit()