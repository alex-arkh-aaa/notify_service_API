from config import settings



async def send_sms(phone: str, message: str) -> bool:
    #мок-реализация, нужно платить для реальных сообщ 
    print(f"[МОК] SMS отправлено на {phone}: {message}")
    return True