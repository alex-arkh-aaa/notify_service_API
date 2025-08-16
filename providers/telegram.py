import telegram
from config import settings
import requests
    
bot = telegram.Bot(token=settings.telegram_token) if settings.telegram_token else None

async def send_telegram(chat_id: int | str, message: str):

    response = requests.get(f"https://api.telegram.org/bot{settings.telegram_token}/getUpdates").json()
    print(response)

    print(bot)
    if not bot:
        print(f"[МОК] Telegram: сообщение для {chat_id}: {message}")
        return True
    try:
        await bot.send_message(
            chat_id=chat_id,
            text=message,
            parse_mode="HTML"  # Добавляем поддержку HTML-разметки
        )
        return True
    except Exception as e:
        print(f"Неожиданная ошибка: {type(e).__name__}: {e}")
    return False
