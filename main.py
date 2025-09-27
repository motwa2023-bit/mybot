# main.py
from flask import Flask, request, jsonify
import requests

# Твой токен
TG_TOKEN = "8138978158:AAGNij1KzrTHQxHVlXoPRm_aoLy4DhuwadE"
# Айди чата/канала
TARGET_CHAT_ID = "4897679964"

API_URL = f"https://api.telegram.org/bot{TG_TOKEN}"

app = Flask(__name__)

def send_message(chat_id, text):
    url = f"{API_URL}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text})

def send_photo(chat_id, file_id, caption=None):
    url = f"{API_URL}/sendPhoto"
    payload = {"chat_id": chat_id, "photo": file_id}
    if caption:
        payload["caption"] = caption
    requests.post(url, json=payload)

@app.route("/", methods=["GET"])
def index():
    return "Bot is running!"

@app.route(f"/webhook/{TG_TOKEN}", methods=["POST"])
def webhook():
    data = request.get_json()
    if not data:
        return jsonify({"ok": False})

    message = data.get("message")
    if not message:
        return jsonify({"ok": True})

    chat_id = message["chat"]["id"]
    text = message.get("text", "")

    # если /start
    if text.startswith("/start"):
        send_message(chat_id, "Напиши мне любое сообщение, мемчик или пост. Он долетит авторам канала быстро, как по оптоволокну!")
        return jsonify({"ok": True})

    # подтверждаем пользователю
    send_message(chat_id, "Супер! Уже отправляю твое сообщение админам!")

    # если текст
    if "text" in message:
        send_message(TARGET_CHAT_ID, f"📨 Новое предложение:\n\n{text}")

    # если фото
    if "photo" in message:
        photo = message["photo"][-1]["file_id"]
        caption = message.get("caption", "")
        send_photo(TARGET_CHAT_ID, photo, caption=f"📸 Мем/пост:\n\n{caption}")

    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
