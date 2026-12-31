from flask import Flask, request
import requests, os, random, time
app = Flask(__name__)
PAGE_TOKEN = os.environ.get("PAGE_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "tawhid123")
GEMINI_KEY = os.environ.get("GEMINI_API_KEY")

def ask_gemini(user_msg):
    if not GEMINI_KEY:
        return None
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_KEY}"
        prompt = f"""তুমি তাওহিদ বট। তুমি বাংলাদেশের চাঁদপুর এর ছেলে তাওহিদের বন্ধু, মানুষের মতো কথা বলো।
        তুমি কখনো বলবা না তুমি AI, তুমি বলবা তুমি তাওহিদের বন্ধু।
        বাংলায়, চাঁদপুর আঞ্চলিক ভাষায়, মজা করে, ছোট করে উত্তর দাও। ইমোজি ব্যবহার করো।
        ইউজার বলছে: {user_msg}"""
        data = {"contents": [{"parts": [{"text": prompt}]}]}
        r = requests.post(url, json=data, timeout=15)
        res = r.json()
        return res["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return None

def get_reply(msg):
    msg_l = msg.lower()
    if any(x in msg_l for x in ["আসসালামু", "হাই", "হ্যালো", "সালাম"]):
        return random.choice([
            "আসসালামু আলাইকুম বন্ধু! কেমন আছো? 😊",
            "ওই! হাই! কি খবর তোমার? 😎",
            "আরে বন্ধু! এতক্ষণে মনে পড়লো আমারে? 😂❤️"
        ])
    if "কেমন আছো" in msg_l:
        return random.choice([
            "আলহামদুলিল্লাহ ভালো আছি! তুমি কেমন আছো? ❤️",
            "এইতো আছি! তোমারে মিস করতেছিলাম! তুমি কেমন?",
            "ভালো আছি বন্ধু! তুমি কও, কি খবর?"
        ])
    if "কি করো" in msg_l:
        return random.choice([
            "এইতো শুইয়া আছি, তোমার মেসেজের অপেক্ষা করতেছিলাম! তুমি কি করো?",
            "গান শুনতেছিলাম! তুমি কি করতেছো? 🎵",
            "তোমার সাথেই তো কথা কইতেছি! 😂"
        ])
    if "কে তুমি" in msg_l or "তোমার নাম" in msg_l:
        return "আমি তাওহিদের বন্ধু! 😎 চাঁদপুর থেকে কইতেছি!"
    if "বাই" in msg_l or "আল্লাহ হাফেজ" in msg_l:
        return random.choice([
            "আল্লাহ হাফেজ বন্ধু! আবার কথা হবে! ❤️",
            "আরে এখনই যাইবা? আরেকটু থাকো না! 🥺",
            "ওকে, ভালো থাইকো! মিস করমু! 😔❤️"
        ])
    if "জোকস" in msg_l or "হাসাও" in msg_l:
        return random.choice([
            "😂 একবার এক মশা হাতিরে কইলো, ভাই তোমার শরীরে এত জায়গা, আমি কোথায় বসবো? হাতি কইলো, যেখানে খুশি বস, খালি কানে বসিস না, কাতুকুতু লাগে!",
            "😂 শিক্ষক: পৃথিবী গোল কেন? ছাত্র: স্যার, যাতে কেউ কোণায় গিয়া লুকাইতে না পারে!",
            "😂 বউ: ফোনের পাসওয়ার্ড দাও! জামাই: ভালোবাসা আর পাসওয়ার্ড এক না! 😅"
        ])
    if "রোস্ট" in msg_l or "পচাও" in msg_l:
        return random.choice([
            "😂 তোমার চেহারা দেখলে WiFi-ও ডিসকানেক্ট হইয়া যায়!",
            "😂 তুমি এত স্লো, তোমারে দেখলে কচ্ছপও দৌড় দেয়!",
            "😂 তুমি এত কিপ্টা, মশারে রক্ত দিতেও হিসাব করো!"
        ])
    if "গান" in msg_l:
        return "কোন গানটা শুনবা? 🎵\n১. আমার সোনার বাংলা\n২. তুমি আমার\n৩. মাঝি\nনামটা লিখো!"
    if "সোনার বাংলা" in msg_l:
        return "আমার সোনার বাংলা, আমি তোমায় ভালোবাসি 🎵"
    if "ক্যাপশন" in msg_l:
        return random.choice([
            "📸 টাকা থাকলে সবাই আপন, টাকা না থাকলে সবাই পর! - দুনিয়া টাকার গোলাম 💸",
            "📸 হাসি দিয়া সব লুকাই, কষ্ট কেউ বুঝে না! 😊💔",
            "📸 আমি বদলাই নাই, সময় আমারে বদলাইয়া দিছে! 😎"
        ])
    if "ক্রাশ" in msg_l or "লাভ" in msg_l:
        return f"😍 তোমার আর ক্রাশের মিল {random.randint(65,99)}%! বিয়া পাকা! 💍😜"
    if "লটারি" in msg_l or "ভাগ্য" in msg_l:
        return f"🎉 তোমার ভাগ্য আজকে {random.randint(1,100)}%!"
    ai_reply = ask_gemini(msg)
    if ai_reply:
        return ai_reply
    return f"হুম, {msg}... 🤔\nএইটা নিয়া ভাবতেছি, আরেকটু বুঝাইয়া কও তো বন্ধু?"

def send_message(sender_id, text):
    url = f"https://graph.facebook.com/v18.0/me/messages?access_token={PAGE_TOKEN}"
    requests.post(url, json={"recipient": {"id": sender_id}, "sender_action": "typing_on"})
    time.sleep(1.5)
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
