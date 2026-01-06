import random
from db import db

def get_sticker(mood):
    rows = db.table("stickers").select("*").eq("mood", mood).execute().data
    if rows and random.random() < 0.20:
        return random.choice(rows)["sticker_id"]