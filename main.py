from flask import Flask, request
import requests
import os
app = Flask(__name__)
PAGE_TOKEN = os.environ.get("PAGE_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "tawhid123")
def get_reply(msg):
    msg = msg.lower()
    if any(x in msg for x in ["hi", "hello", "hey", "salam", "assalamu"]):
        return "Assalamu Alaikum! Ami TawhidBot009. Kemon acho?"
    if "kemon acho" in msg or "kemon" in msg:
        return "Alhamdulillah ami valo achi! Tumi kemon acho?"
    if "ki koro" in msg:
        return "Tumar sathe kotha boltesi! Tumi ki korteso?"
    if "ke tumi" in msg or "nam ki" in msg:
        return "Ami TawhidBot009. Tawhid amare banaise!"
    if "help" in msg:
        return "Ami ja pari:\n1. Hi likho\n2. Kemon acho likho\n3. Ke tumi likho\n4. Bye likho"
    if "bye" in msg or "allah hafez" in msg:
        return "Allah Hafez! Abar kotha hobe InshaAllah!"
    return f"Bujhlam! Tumi bolso: {msg}\n\nAro kotha bolte 'help' likho!"
def send_message(sender_id, text):
    url = f"https://graph.facebook.com/v18.0/me/messages?access_token={PAGE_TOKEN}"
    data = {"recipient": {"id": sender_id}, "message": {"text": text}}
    requests.post(url, json=data)
@app.route('/', methods=['GET'])
def home():
    return "TawhidBot009 is Running!"
@app.route('/webhook', methods=['GET'])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Forbidden", 403
@app.route('/webhook', methods=['POST'])
def webhook():
    body = request.get_json()
    if body.get("object") == "page":
        for entry in body.get("entry", []):
            for event in entry.get("messaging", []):
                sender_id = event["sender"]["id"]
                if "message" in event and "text" in event["message"]:
                    reply = get_reply(event["message"]["text"])
                    send_message(sender_id, reply)
        return "EVENT_RECEIVED", 200
    return "Not Found", 404
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=port)
