from db import save_message

def remember(uid, user_msg, reply, mood):
    save_message(uid, user_msg, reply, mood)