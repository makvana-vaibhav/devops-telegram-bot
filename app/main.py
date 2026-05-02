from fastapi import FastAPI, Request
from app.bot.handler import handle_message

app = FastAPI()

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    handle_message(data)
    return {"ok": True}