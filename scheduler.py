from apscheduler.schedulers.asyncio import AsyncIOScheduler
from db import db

scheduler = AsyncIOScheduler()

async def good_morning(app):
    users = db.table("users").select("id").execute().data
    for u in users:
        await app.bot.send_message(u["id"], "Good morning ☀️ Hinata was thinking about you 💜")

async def good_night(app):
    users = db.table("users").select("id").execute().data
    for u in users:
        await app.bot.send_message(u["id"], "Good night 🌙 Sweet dreams 💫")

def start_scheduler(app):
    scheduler.add_job(good_morning, "cron", hour=8, args=[app])
    scheduler.add_job(good_night, "cron", hour=23, args=[app])
    scheduler.start()