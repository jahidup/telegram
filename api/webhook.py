import os
import logging
from fastapi import FastAPI, Request, Response
from telegram import Update

# Apna bot logic import karein
from bot_core import application

logging.basicConfig(level=logging.INFO)

app = FastAPI()


@app.post("/api/webhook")
async def webhook(request: Request):
    """Telegram se aane wale updates ko receive karein aur process karein."""
    data = await request.json()

    # Update object banayein
    update = Update.de_json(data, application.bot)

    # Bot ke handlers ko update process karne dein
    await application.process_update(update)

    return Response(status_code=200)


@app.get("/api/health")
async def health():
    """Health check endpoint (Vercel uptime monitoring ke liye)."""
    return {"status": "ok"}
