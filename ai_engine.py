import httpx
from config import CHATGPT_API

async def ask_ai(text):
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.get(CHATGPT_API + text)
        return r.json().get("reply", "Hmm… I’m thinking 💭")