from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "DEEAD0DUZZRIBRCJTHXBPRGIXIUAXGSVCYFRJIBUBHSYEWGZTNRHQLMLUHJJTAQT"
BASE_URL = f"https://botapi.rubika.ir/v3/{TOKEN}"

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    data = request.json
    if not data or "data" not in data:
        return "no data", 200

    updates = data["data"].get("updates", [])
    for update in updates:
        if update["type"] == "NewMessage":
            chat_id = update["chat_id"]
            text = update["new_message"].get("text", "")
            # پاسخ ساده برای تست
            if text == "/start":
                requests.post(f"{BASE_URL}/sendMessage", json={"chat_id": chat_id, "text": "ربات فعال است ✅"})
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
