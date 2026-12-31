from flask import Flask, request
import requests, os, random
app = Flask(__name__)
PAGE_TOKEN = os.environ.get("PAGE_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "tawhid123")

JOKES = [
    "😂 একবার এক মশা হাতিরে কইলো, ভাই তোমার শরীরে এত জায়গা, আমি কোথায় বসবো? হাতি কইলো, যেখানে খুশি বস, খালি কানে বসিস না, কাতুকুতু লাগে!",
    "😂 শিক্ষক: বলো তো, পৃথিবী গোল কেন? ছাত্র: স্যার, যাতে কেউ কোণায় গিয়া লুকাইতে না পারে!",
    "😂 বউ: তুমি আমারে ভালোবাসো? জামাই: হ্যাঁ! বউ: তাইলে ফোনের পাসওয়ার্ড দাও! জামাই: ভালোবাসা আর পাসওয়ার্ড এক না! 😅",
    "😂 ডাক্তার: তোমার সমস্যা কি? রোগী: ডাক্তার সাব, আমি সব ভুইলা যাই! ডাক্তার: কবে থেকে? রোগী: কবে থেকে কি? 🤣",
    "😂 মা: পরীক্ষায় কত পাইছো? ছেলে: ১০০! মা: সত্যি? ছেলে: হ্যাঁ, ৪ বিষয়ে মিলাইয়া ১০০! 🤣"
]

ROASTS = [
    "😂 তোমার চেহারা দেখলে WiFi-ও ডিসকানেক্ট হইয়া যায়!",
    "😂 তুমি এত স্লো, তোমারে দেখলে কচ্ছপও দৌড় দেয়!",
    "😂 তোমার বুদ্ধি এত বেশি যে, গুগলও তোমারে দেখলে সার্চ করা বন্ধ কইরা দেয়!",
    "😂 তুমি এত কিপ্টা, মশারে রক্ত দিতেও হিসাব করো!",
    "😂 তোমার ফোনের চার্জের চেয়ে তোমার ব্রেইনের চার্জ কম!"
]

def get_reply(msg):
    msg = msg.lower()

    # --- নতুন মজা ---
    if "রোস্ট" in msg or "পচাও" in msg or "পচা" in msg:
        return random.choice(ROASTS)
    if "লাভ" in msg or "love" in msg or "ভালোবাসা কত" in msg:
        num = random.randint(50, 100)
        return f"❤️ তোমার ভালোবাসার পারসেন্টেজ {num}%! 🥰\nএইটা তো সত্যিকারের ভালোবাসা!"
    if "আমি কেমন" in msg or "আমি কে" in msg:
        return random.choice([
            "তুমি তো একদম হিরো! 😎🔥",
            "তুমি তো আমার বেস্ট ফ্রেন্ড! ❤️",
            "তুমি তো অনেক কিউট! 🥰",
            "তুমি তো পাগল একটা! 😂❤️"
        ])
    if "খিদা" in msg or "ক্ষুধা" in msg or "খাবার" in msg:
        return "খিদা লাগছে? যাও বিরিয়ানি খাইয়া আসো! 🍗😋\nআমার জন্য এক প্যাকেট আনো!"
    if "বোরিং" in msg or "বোর" in msg:
        return "বোরিং লাগতেছে? চলো খেলি!\n'জোকস' লিখো, 'রোস্ট' লিখো, 'লাভ' লিখো! 😂"
    if "ঘুম" in msg:
        return "ঘুম আসতেছে? যাও ঘুমাও! 😴\nআমি পাহারা দিতেছি!"
    if "টাকা" in msg:
        return "টাকা? দুনিয়া টাকার গোলাম! 💸😂\nতুমিও কি টাকার গোলাম?"

    # --- আগের মজা ---
    if "জোকস" in msg or "জোক" in msg or "হাসাও" in msg or "মজা" in msg:
        return random.choice(JOKES)
    if "ধাঁধা" in msg or "ধাধা" in msg:
        return random.choice([
            "ধাঁধা: কোন জিনিস সবসময় আসে কিন্তু কখনো পৌঁছায় না? 🤔\nউত্তর: আগামীকাল!",
            "ধাঁধা: কোন জিনিস ভাঙলে শব্দ হয় না? 🤔\nউত্তর: মন! 💔",
            "ধাঁধা: ডিমের আগে মুরগি নাকি মুরগির আগে ডিম? 🤔"
        ])
    if "লটারি" in msg or "ভাগ্য" in msg:
        num = random.randint(1, 100)
        if num > 80:
            return f"🎉 তোমার ভাগ্য আজকে {num}%! আজকে তোমার দিন!"
        elif num > 50:
            return f"😊 তোমার ভাগ্য আজকে {num}%! মোটামুটি ভালো যাইবো!"
        else:
            return f"🥲 তোমার ভাগ্য আজকে {num}%! আজকে ঘরে বইসা থাকো!"
    if "কে সেরা" in msg or "সেরা কে" in msg:
        return "অবশ্যই তাওহিদ সেরা! 😎🔥"
    if "বিয়ে" in msg:
        return "বিয়ে করবা? পাত্রী দেখবো নাকি? 😜💍"
    if "ভুত" in msg or "ভূত" in msg:
        return "ভুত! 👻 ভয় পাইছো? আমি আছি না, ভয় নাই!"

    # --- গান আগের গুলা ---
    if "গান" in msg:
        return "কোন গানটা শুনবা? 🎵\n\n১. আমার সোনার বাংলা\n২. তুমি আমার\n৩. একটা ছিলো সোনার কন্যা\n৪. মাঝি\n\nনামটা লিখো!"
    if "সোনার বাংলা" in msg:
        return "আমার সোনার বাংলা, আমি তোমায় ভালোবাসি 🎵\nচিরদিন তোমার আকাশ, তোমার বাতাস, আমার প্রাণে বাজায় বাঁশি।"
    if "তুমি আমার" in msg:
        return "তুমি আমার মনের মানুষ 🎵\nতুমি ছাড়া আমি শূন্য!"
    if "সোনার কন্যা" in msg:
        return "একটা ছিলো সোনার কন্যা 🎵\nমেঘ বরণ কেশ, ভাটি অঞ্চলে ছিলো সেই কন্যার দেশ।"
    if "মাঝি" in msg:
        return "মাঝি বাইয়া যাও রে 🎵\nঅকূল দরিয়ার মাঝে, আমার ভাঙা নাও রে মাঝি বাইয়া যাও রে।"

    # --- আগের কথা ---
    if any(x in msg for x in ["আসসালামু", "হাই", "হ্যালো", "সালাম"]):
        return "আসসালামু আলাইকুম! আমি তাওহিদ বট। কেমন আছো? 😊\nমজা করতে 'জোকস' লিখো!"
    if "কেমন আছো" in msg or "কেমন" in msg:
        return "আলহামদুলিল্লাহ আমি ভালো আছি! তুমি কেমন আছো?"
    if "কি করো" in msg or "কি করতেছো" in msg:
        return "তোমার সাথে কথা বলতেছি! তুমি কি করতেছো?"
    if "কে তুমি" in msg or "তোমার নাম" in msg or "নাম কি" in msg:
        return "আমি তাওহিদ বট। তাওহিদ আমারে বানাইছে! আমি সবচেয়ে মজার বট! 😎"
    if "সাহায্য" in msg or "হেল্প" in msg or "কি পারো" in msg:
        return "আমি যা পারি:\n১. জোকস 😂\n২. রোস্ট - পচাইতে চাইলে 😂\n৩. লাভ - ভালোবাসা কত % ❤️\n৪. ধাঁধা 🤔\n৫. লটারি 🎉\n৬. গান শোনাও 🎵\n৭. আমি কেমন\n৮. খিদা / বোরিং / ঘুম / টাকা"
    if "ভালো" in msg:
        return "শুনে খুশি হইলাম! ❤️"
    if "বাই" in msg or "আল্লাহ হাফেজ" in msg:
        return "আল্লাহ হাফেজ! আবার কথা হবে ইনশাআল্লাহ! 😂"
    if "ভালোবাসি" in msg:
        return "আও! আমিও তোমাকে ভালোবাসি! 😍"
    if "ধন্যবাদ" in msg:
        return "তোমাকে স্বাগতম! ❤️"
    return f"বুঝলাম! তুমি বলছো: {msg}\n\nমজা করতে 'রোস্ট' লিখো! 😂\nভালোবাসা মাপতে 'লাভ' লিখো! ❤️"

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
