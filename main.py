from flask import Flask, request
import requests
import os
app = Flask(__name__)
PAGE_TOKEN = os.environ.get("PAGE_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "tawhid123")

def get_reply(msg):
    msg = msg.lower()

    # গান
    if "গান" in msg or "gaan" in msg:
        return "কোন গানটা শুনবা? 🎵\n\n১. আমার সোনার বাংলা\n২. তুমি আমার\n৩. একটা ছিলো সোনার কন্যা\n৪. মাঝি\n\nনামটা লিখো, আমি লাইন শোনাই!"

    if "সোনার বাংলা" in msg:
        return "আমার সোনার বাংলা, আমি তোমায় ভালোবাসি 🎵\nচিরদিন তোমার আকাশ, তোমার বাতাস, আমার প্রাণে বাজায় বাঁশি।"
    if "তুমি আমার" in msg:
        return "তুমি আমার মনের মানুষ 🎵\nতুমি ছাড়া আমি শূন্য,\nতোমায় ছাড়া বাঁচবো না।"
    if "সোনার কন্যা" in msg:
        return "একটা ছিলো সোনার কন্যা 🎵\nমেঘ বরণ কেশ,\nভাটি অঞ্চলে ছিলো সেই কন্যার দেশ।"
    if "মাঝি" in msg:
        return "মাঝি বাইয়া যাও রে 🎵\nঅকূল দরিয়ার মাঝে,\nআমার ভাঙা নাও রে মাঝি\nবাইয়া যাও রে।"

    if any(x in msg for x in ["আসসালামু", "হাই", "হ্যালো", "সালাম"]):
        return "আসসালামু আলাইকুম! আমি তাওহিদ বট। কেমন আছো?"
    if "কেমন আছো" in msg or "কেমন" in msg:
        return "আলহামদুলিল্লাহ আমি ভালো আছি! তুমি কেমন আছো?"
    if "কি করো" in msg or "কি করতেছো" in msg:
        return "তোমার সাথে কথা বলতেছি! তুমি কি করতেছো?"
    if "কে তুমি" in msg or "তোমার নাম" in msg:
        return "আমি তাওহিদ বট। তাওহিদ আমারে বানাইছে!"
    if "সাহায্য" in msg or "হেল্প" in msg:
        return "আমি যা পারি:\n১. হাই লিখো\n২. কেমন আছো লিখো\n৩. গান শোনাও লিখো 🎵\n৪. বাই লিখো"
    if "ভালো" in msg:
        return "শুনে খুশি হইলাম! ❤️"
    if "বাই" in msg or "আল্লাহ হাফেজ" in msg:
        return "আল্লাহ হাফেজ! আবার কথা হবে ইনশাআল্লাহ!"
    if "ভালোবাসি" in msg:
        return "আও! আমিও তোমাকে ভালোবাসি! 😍"
    return f"বুঝলাম! তুমি বলছো: {msg}\n\nগান শুনতে 'গান শোনাও' লিখো! 🎵"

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
