from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY

db = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_user(uid):
    return db.table("users").select("*").eq("id", uid).execute().data

def create_user(uid, username, first):
    db.table("users").insert({
        "id": uid,
        "username": username,
        "first_name": first
    }).execute()

def save_message(uid, user_msg, bot_reply, mood):
    db.table("messages").insert({
        "user_id": uid,
        "user_msg": user_msg,
        "hinata_reply": bot_reply,
        "mood": mood
    }).execute()