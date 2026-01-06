async def detect_mood(text, ai):
    prompt = f"Detect the user's mood in one word: {text}"
    mood = await ai(prompt)
    return mood.lower().strip()