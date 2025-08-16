from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
#from database import crud, models
#from .database.database import SessionLocal, engine
from schemas.notifications import *
from providers import email, sms, telegram  

#models.Base.metadata.create_all(bind=engine)
app = FastAPI()

# Зависимость для БД
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
@app.get("/notify")
async def get():
    return 'success'


@app.post("/notify", response_model=NotificationResponse)
async def notify(request: NotificationRequest):
    for channel in request.channels:
        try:
            success = False
            contacts = request.contacts
            
            if channel == "email" and contacts.email:
                success = await email.send_email(contacts.email, request.message)
            elif channel == "telegram" and contacts.telegram_id:
                success = await telegram.send_telegram(contacts.telegram_id, request.message)
            elif channel == "sms" and contacts.phone:
                success = await sms.send_telegram(contacts.phone, request.message)

            if success:
                return {
                    "status": "success",
                    "channel": channel
                }

        except Exception as e:
            continue

    return {
        "status": "failed",
        "error": "Все каналы недоступны"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)