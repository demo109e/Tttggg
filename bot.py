from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Get token from environment (Render → Environment Variables)
TOKEN = os.environ.get("BOT_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

@app.route("/")
def home():
    return "Bot is running!"

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    data = request.get_json()

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "").lower()

        # Reply only when user says "hi"
        if text == "hi":
            reply = "hello 👋"
            requests.post(f"{BASE_URL}/sendMessage", json={
                "chat_id": chat_id,
                "text": reply
            })

    return "ok"
