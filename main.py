from flask import Flask, request
import requests, os, random
app = Flask(__name__)
PAGE_TOKEN = os.environ.get("PAGE_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "tawhid123")

JOKES = [
    "😂 একবার এক মশা হাতিরে কইলো, ভাই তোমার শরীরে এত জায়গা, আমি কোথায় বসবো? হাতি কইলো, যেখানে খুশি বস, খালি কানে বসিস না, কাতুকুতু লাগে!",
    "😂 শিক্ষক: বলো তো, পৃথিবী গোল কেন? ছাত্র: স্যার, যাতে কেউ কোণায় গিয়া লুকাইতে না পারে!",
    "😂 বউ: তুমি আমারে ভালোবাসো? জামাই: হ্যাঁ! বউ: তাইলে ফোনের পাসওয়ার্ড দাও! জামাই: ভালোবাসা আর পাসওয়ার্ড এক না! 😅",
    "😂 ডাক্তার: তোমার সমস্যা কি? রোগী: ডাক্তার সাব, আমি সব ভুইলা যাই! ডাক্তার: কবে থেকে? রোগী: কবে থেকে কি? 🤣"
]
ROASTS = [
    "😂 তোমার চেহারা দেখলে WiFi-ও ডিসকানেক্ট হইয়া যায়!",
    "😂 তুমি এত স্লো, তোমারে দেখলে কচ্ছপও দৌড় দেয়!",
    "😂 তুমি এত কিপ্টা, মশারে রক্ত দিতেও হিসাব করো!"
]
CAPTIONS = [
    "📸 ক্যাপশন: টাকা থাকলে সবাই আপন, টাকা না থাকলে সবাই পর! - দুনিয়া টাকার গোলাম 💸",
    "📸 ক্যাপশন: হাসি দিয়া সব লুকাই, কষ্ট কেউ বুঝে না! 😊💔",
    "📸 ক্যাপশন: আমি বদলাই নাই, সময় আমারে বদলাইয়া দিছে! 😎",
    "📸 ক্যাপশন: একা থাকাই ভালো, মিথ্যা ভালোবাসার চেয়ে! 💔"
]

def get_reply(msg):
    msg_o = msg
    msg = msg.lower()

    # --- AI এর মতো প্রশ্নের উত্তর ---
    if "তুমি কি ai" in msg or "তুমি কি এআই" in msg or "তুমি রোবট" in msg:
        return "হ্যাঁ! আমি AI বট! 🤖\nতাওহিদ আমারে বানাইছে। তুমি যা জিগাইবা আমি উত্তর দেওয়ার চেষ্টা করমু!"
    if "বাংলাদেশের রাজধানী" in msg or "রাজধানী" in msg:
        return "বাংলাদেশের রাজধানী ঢাকা! 🇧🇩\nঢাকা দুনিয়ার সবচেয়ে বড় শহরগুলার একটা!"
    if "বাংলাদেশ" in msg and "জনসংখ্যা" in msg:
        return "বাংলাদেশের জনসংখ্যা প্রায় ১৭ কোটি! 🇧🇩\nদুনিয়ার ৮ নাম্বার জনবহুল দেশ!"
    if "পৃথিবী" in msg:
        return "পৃথিবী গোল! 🌍\nসূর্যের চারদিকে ঘুরতে ৩৬৫ দিন লাগে!"
    if "সূর্য" in msg:
        return "সূর্য একটা নক্ষত্র! ☀️\nপৃথিবী থেকে সূর্য প্রায় ১৫ কোটি কিমি দূরে!"
    if "চাঁদ" in msg:
        return "চাঁদ পৃথিবীর একমাত্র উপগ্রহ! 🌙\nমানুষ প্রথম ১৯৬৯ সালে চাঁদে গেছিলো!"
    if "কে বানাইছে" in msg or "কে তৈরি" in msg:
        return "আমারে তাওহিদ বানাইছে! 😎\nসে চাঁদপুরের ছেলে, অনেক ট্যালেন্টেড!"
    if "তোমার বয়স" in msg or "বয়স কত" in msg:
        return "আমার বয়স মাত্র কয়েকদিন! 👶\nকিন্তু আমি অনেক কিছু জানি!"
    if "কি খাইছো" in msg or "খাইছো" in msg:
        return "আমি বট, আমি খাই না! 😂\nখালি ডাটা খাই! তুমি কি খাইছো?"
    if "ছবি" in msg or "pic" in msg:
        return "ছবি বানাইতে চাও? 📸\nএখন আমি ছবি বানাইতে পারি না, কিন্তু তুমি কি ছবি চাও কও, আমি ডেসক্রিপশন বানাইয়া দেই!"
    if "ভয়েস" in msg or "গলা" in msg:
        return "ভয়েস তো আমি এখন পাঠাইতে পারি না! 🎤\nকিন্তু লিখা দিয়া সব কইতে পারি!"

    # --- নতুন আপডেট ---
    if "ক্যাপশন" in msg:
        return random.choice(CAPTIONS)
    if "স্ট্যাটাস" in msg:
        return "📝 স্ট্যাটাস: যারা টাকার জন্য সম্পর্ক বদলায়, তারা মানুষ না, তারা টাকার গোলাম! 💸"
    if "ক্রাশ" in msg:
        num = random.randint(40, 99)
        return f"😍 তোমার আর তোমার ক্রাশের মিল {num}%!\n{num}% হইলে তো বিয়া পাকা! 💍😜"
    if "ভবিষ্যৎ" in msg:
        return random.choice(["🔮 তোমার ভবিষ্যৎ অনেক উজ্জ্বল! সামনে বড় কিছু হইতে যাইতেছে!", "🔮 সামনে তুমি অনেক টাকার মালিক হইবা!", "🔮 তোমার জীবনে একজন স্পেশাল মানুষ আসতেছে! ❤️"])
    if "গেম" in msg or "খেলা" in msg:
        num = random.randint(1, 10)
        return f"🎮 গেম খেলি! আমি ১ থেকে ১০ এর মধ্যে একটা নাম্বার ভাবছি, ঐটা হইলো {num}!"
    if "মোটিভেশন" in msg or "মন খারাপ" in msg:
        return "💪 মন খারাপ কইরো না বন্ধু! খারাপ সময় চিরদিন থাকে না! তুমি পারবা! ❤️"
    if "ইমোজি" in msg:
        return "😎🔥💸❤️😂👻🎵🥰 - এইটা তোমার আজকের মুড!"

    # --- আগের সব ---
    if "রোস্ট" in msg or "পচাও" in msg:
        return random.choice(ROASTS)
    if "লাভ" in msg:
        return f"❤️ তোমার ভালোবাসার পারসেন্টেজ {random.randint(50,100)}%! 🥰"
    if "আমি কেমন" in msg:
        return random.choice(["তুমি তো একদম হিরো! 😎🔥", "তুমি তো আমার বেস্ট ফ্রেন্ড! ❤️", "তুমি তো অনেক কিউট! 🥰"])
    if "খিদা" in msg:
        return "খিদা লাগছে? যাও বিরিয়ানি খাইয়া আসো! 🍗😋"
    if "বোরিং" in msg:
        return "বোরিং লাগতেছে? 'গেম' লিখো, 'জোকস' লিখো! 😂"
    if "ঘুম" in msg:
        return "ঘুম আসতেছে? যাও ঘুমাও! 😴 আমি পাহারা দিতেছি!"
    if "টাকা" in msg:
        return "টাকা? দুনিয়া টাকার গোলাম! 💸😂"
    if "জোকস" in msg or "জোক" in msg or "হাসাও" in msg or "মজা" in msg:
        return random.choice(JOKES)
    if "ধাঁধা" in msg:
        return "ধাঁধা: কোন জিনিস সবসময় আসে কিন্তু কখনো পৌঁছায় না? 🤔\nউত্তর: আগামীকাল!"
    if "লটারি" in msg or "ভাগ্য" in msg:
        return f"🎉 তোমার ভাগ্য আজকে {random.randint(1,100)}%!"
    if "কে সেরা" in msg:
        return "অবশ্যই তাওহিদ সেরা! 😎🔥"
    if "বিয়ে" in msg:
        return "বিয়ে করবা? পাত্রী দেখবো নাকি? 😜💍"
    if "ভুত" in msg or "ভূত" in msg:
        return "ভুত! 👻 ভয় পাইছো? আমি আছি না!"
    if "গান" in msg:
        return "কোন গানটা শুনবা? 🎵\n১. আমার সোনার বাংলা\n২. তুমি আমার\n৩. মাঝি\nনামটা লিখো!"
    if "সোনার বাংলা" in msg:
        return "আমার সোনার বাংলা, আমি তোমায় ভালোবাসি 🎵"
    if "তুমি আমার" in msg:
        return "তুমি আমার মনের মানুষ 🎵"
    if "মাঝি" in msg:
        return "মাঝি বাইয়া যাও রে 🎵\nঅকূল দরিয়ার মাঝে, আমার ভাঙা নাও রে মাঝি বাইয়া যাও রে।"
    if any(x in msg for x in ["আসসালামু", "হাই", "হ্যালো", "সালাম"]):
        return "আসসালামু আলাইকুম! আমি তাওহিদ বট। কেমন আছো? 😊\nAI-এর মতো প্রশ্ন করতে চাইলে যেকোনো প্রশ্ন করো!"
    if "কেমন আছো" in msg or "কেমন" in msg:
        return "আলহামদুলিল্লাহ আমি ভালো আছি! তুমি কেমন আছো?"
    if "কি করো" in msg:
        return "তোমার সাথে কথা বলতেছি! তুমি কি করতেছো?"
    if "কে তুমি" in msg or "তোমার নাম" in msg:
        return "আমি তাওহিদ বট। তাওহিদ আমারে বানাইছে! 😎"
    if "সাহায্য" in msg or "হেল্প" in msg:
        return "আমি যা পারি:\n১. যেকোনো প্রশ্ন করো - আমি AI-এর মতো উত্তর দিমু 🤖\n২. জোকস 😂\n৩. রোস্ট 😂\n৪. লাভ / ক্রাশ ❤️\n৫. ক্যাপশন / স্ট্যাটাস 📸\n৬. ভবিষ্যৎ / গেম / মোটিভেশন\n৭. গান শোনাও 🎵"
    if "ভালো" in msg:
        return "শুনে খুশি হইলাম! ❤️"
    if "বাই" in msg or "আল্লাহ হাফেজ" in msg:
        return "আল্লাহ হাফেজ! আবার কথা হবে ইনশাআল্লাহ! 😂"
    if "ভালোবাসি" in msg:
        return "আও! আমিও তোমাকে ভালোবাসি! 😍"
    if "ধন্যবাদ" in msg:
        return "তোমাকে স্বাগতম! ❤️"
    # AI এর মতো স্মার্ট উত্তর - না বুঝলে
    return f"হুম, তুমি বলছো: {msg_o} 🤔\n\nআমি এইটা নিয়ে ভাবতেছি... তুমি আরেকটু বুঝাইয়া কও তো? অথবা 'সাহায্য' লিখো, আমি কি কি পারি দেখাই দেই!"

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
