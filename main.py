const express = require('express');
const axios = require('axios');
const app = express();
app.use(express.json());

const PAGE_TOKEN = process.env.PAGE_TOKEN;
const VERIFY_TOKEN = process.env.VERIFY_TOKEN || "tawhid123";

// Verify Webhook
app.get('/webhook', (req, res) => {
  let mode = req.query['hub.mode'];
  let token = req.query['hub.verify_token'];
  let challenge = req.query['hub.challenge'];
  if (mode && token) {
    if (mode === 'subscribe' && token === VERIFY_TOKEN) {
      console.log('WEBHOOK VERIFIED');
      res.status(200).send(challenge);
    } else {
      res.sendStatus(403);
    }
  }
});

// Receive Message
app.post('/webhook', (req, res) => {
  let body = req.body;
  if (body.object === 'page') {
    body.entry.forEach(function(entry) {
      let webhook_event = entry.messaging[0];
      let sender_psid = webhook_event.sender.id;
      if (webhook_event.message && webhook_event.message.text) {
        let userMsg = webhook_event.message.text.toLowerCase();
        let reply = getReply(userMsg);
        sendMessage(sender_psid, reply);
      }
    });
    res.status(200).send('EVENT_RECEIVED');
  } else {
    res.sendStatus(404);
  }
});

// Smart Reply Logic
function getReply(msg) {
  if (msg.includes('hi') || msg.includes('hello') || msg.includes('hey') || msg.includes('salam') || msg.includes('assalamu')) {
    return "Assalamu Alaikum! Ami TawhidBot009. Kemon acho?";
  }
  if (msg.includes('kemon acho') || msg.includes('kemon') || msg.includes('kmn')) {
    return "Alhamdulillah ami valo achi! Tumi kemon acho?";
  }
  if (msg.includes('ki koro') || msg.includes('ki korteso')) {
    return "Tumar sathe kotha boltesi! Tumi ki korteso?";
  }
  if (msg.includes('ke tumi') || msg.includes('tumar nam') || msg.includes('nam ki')) {
    return "Ami TawhidBot009. Tawhid amare banaise!";
  }
  if (msg.includes('help') || msg.includes('sahajjo')) {
    return "Ami ja pari:\n1. Hi likho\n2. Kemon acho likho\n3. Ke tumi likho\n4. Bye likho";
  }
  if (msg.includes('valo') || msg.includes('vlo')) {
    return "Shune khushi hoilam! ❤️";
  }
  if (msg.includes('bye') || msg.includes('allah hafez')) {
    return "Allah Hafez! Abar kotha hobe InshaAllah!";
  }
  if (msg.includes('love') || msg.includes('valobashi')) {
    return "Aww! Amio tumake valobashi! 😍";
  }
  return "Bujhlam! Tumi bolso: " + msg + "\n\nAro kotha bolte 'help' likho!";
}

// Send Message
async function sendMessage(sender_psid, response) {
  try {
    await axios.post(`https://graph.facebook.com/v18.0/me/messages?access_token=${PAGE_TOKEN}`, {
      recipient: { id: sender_psid },
      message: { text: response }
    });
    console.log('Reply sent!');
  } catch (e) {
    console.log('Error:', e.response?.data || e.message);
  }
}

app.get('/', (req, res) => res.send('TawhidBot009 is Running!'));
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log('Server running on ' + PORT));
