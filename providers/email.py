from smtplib import SMTP
from email.mime.text import MIMEText
from config import settings
from typing import Optional

async def send_email(to: str, message: str) -> bool:
    if not settings.smtp_login:  # Мок-режим
        print(f"[МОК] Email отправлен на {to}: {message}")
        return True

    msg = MIMEText(message)
    msg["Subject"] = "Уведомление"
    msg["From"] = settings.smtp_login
    msg["To"] = to
    
    try:
        with SMTP(settings.smtp_server, settings.smtp_port) as server:
            server.starttls()
            server.login(settings.smtp_login, settings.smtp_password)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False
    