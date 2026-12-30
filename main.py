from flask import Flask, request
import requests, os
app = Flask(__name__)
VERIFY_TOKEN = "tawhid123"
PAGE_TOKEN = os.environ.get("PAGE_TOKEN")
@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Wrong token", 403
@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    for entry in data.get("entry", []):
        for event in entry.get("messaging", []):
            sender = event["sender"]["id"]
            if "message" in event and "text" in event["message"]:
                text = event["message"]["text"].lower()
                if "hi" in text or "hello" in text or "assalam" in text:
                    reply = "Assalamu Alaikum! Ami TawhidBot009. Kemon acho?"
                else:
                    reply = "Tumi bolso: " + event["message"]["text"]
                requests.post("https://graph.facebook.com/v19.0/me/messages", params={"access_token": PAGE_TOKEN}, json={"recipient": {"id": sender}, "message": {"text": reply}})
    return "ok", 200
@app.route('/')
def home():
    return "Bot is running!"
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
