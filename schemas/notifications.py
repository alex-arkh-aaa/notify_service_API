from pydantic import BaseModel
from typing import Optional, List

class UserContacts(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
    telegram_id: Optional[str] = None


class NotificationRequest(BaseModel):
    user_id: int
    message: str
    channels: List[str] = ["email", "sms", "telegram"]
    contacts: UserContacts  # Добавляем контакты в запрос


class NotificationResponse(BaseModel):
    status: str  # "success"|"failed"
    channel: Optional[str] = None
    error: Optional[str] = None

