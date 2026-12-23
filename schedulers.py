import os
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from dotenv import load_dotenv
from loader import bot

load_dotenv()
guruh_id = os.getenv("GURUH_ID")

scheduler = AsyncIOScheduler(timezone="Asia/Tashkent")

async def send_daily_message():
    try:
        matn = (
            "Assalomu alaykum qardoshlar 👋\n"
            "iltimos kommunal to'lovni tekshirib qo'yaylik 📲\n\n"
            "agar to'lov qilsangiz guruhga check tashlashni unutmang😇\n\n"
            "1.Svet code: 0293805\n2.Suv code: 2628336808\n3.Gas code: 09271757\n4.Jeck code: 1393696170\n\n"

        )
        await bot.send_message(chat_id=guruh_id, text=matn)
    except Exception as e:
        print(f"Xabar yuborishda xatolik: {e}")

scheduler.add_job(send_daily_message, "cron", hour=7, minute=00)


def start_scheduler():
    scheduler.start()