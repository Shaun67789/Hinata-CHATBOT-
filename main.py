import asyncio, random
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

from config import BOT_TOKEN, OWNER_ID
from db import get_user, create_user
from ai_engine import ask_ai
from mood_engine import detect_mood
from memory_engine import remember
from sticker_engine import get_sticker
from scheduler import start_scheduler
from owner import OWNER_NAME, OWNER_USERNAME

CALL_NAMES = ["janu", "baby", "honey", "cutie", "shona", "sweetheart"]
EMOJIS = ["💜","✨","🥺","😊","🌸","💕","💫"]
JEALOUS_AFTER = timedelta(hours=6)

async def handler(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat
    text = update.message.text or ""
    bot_username = ctx.bot.username.lower()

    # Group trigger
    if chat.type != "private":
        if "hinata" not in text.lower() and f"@{bot_username}" not in text.lower():
            return

    u = get_user(user.id)
    if not u:
        create_user(user.id, user.username, user.first_name)

    await ctx.bot.send_chat_action(chat.id, "typing")

    mood = await detect_mood(text, ask_ai)

    call = random.choice(CALL_NAMES)
    emoji = random.choice(EMOJIS)

    prompt = f"""
You are Hinata Hiyuga.
Be cute, shy, affectionate, friendly, supportive.
Use emojis.
Sometimes call the user "{call}".
User message: {text}
"""

    reply = await ask_ai(prompt)
    reply += " " + emoji

    if user.id == OWNER_ID:
        reply += f"\n\nMy creator is {OWNER_NAME} 💜 ({OWNER_USERNAME})"

    await update.message.reply_text(reply)
    remember(user.id, text, reply, mood)

    sticker = get_sticker(mood)
    if sticker:
        await update.message.reply_sticker(sticker)

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handler))
    start_scheduler(app)

    print("Hinata is running 🌸")

    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())