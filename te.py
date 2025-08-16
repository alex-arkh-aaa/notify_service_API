import smtplib
from email.mime.text import MIMEText

# Настройки (замените на свои)
login = "cfifhappy@gmail.com"
password = "lgzmxxiftxtyrskx"
to_email = "alex.arkhangelskiy0001@gmail.com"

# Создаем письмо
msg = MIMEText("Текст письма")
msg["From"] = login
msg["To"] = to_email
msg["Subject"] = "Тема"

# Отправка
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(login, password)
    server.send_message(msg)