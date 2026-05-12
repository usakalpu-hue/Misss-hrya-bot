import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
from threading import Thread

# ===== BOT TOKEN =====
TOKEN = "8770064110:AAHY5gPHP-q5o1_isjtzt5qm85W58mJFc-k"

bot = telebot.TeleBot(TOKEN)

# ===== CHANNEL LINKS =====
DEMO_CHANNEL = "https://t.me/+-h-JnPNb6nk0NDZl"
PROOF_CHANNEL = "https://t.me/+vXfokBt_60BkMzBl"
BACKUP_CHANNEL = "https://t.me/+_gDBOPRn1Ao5MjU9"

# ===== START MESSAGE =====
@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup(row_width=1)

    btn1 = InlineKeyboardButton("🎬 Demo Video Channel", url=DEMO_CHANNEL)
    btn2 = InlineKeyboardButton("✅ Proof Channel", url=PROOF_CHANNEL)
    btn3 = InlineKeyboardButton("📦 Backup Channel", url=BACKUP_CHANNEL)

    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        "🔥 Welcome To Official Bot 🔥\n\nChoose Any Option Below 👇",
        reply_markup=markup
    )

# ===== KEEP ALIVE =====
app = Flask('')

@app.route('/')
def home():
    return "Bot Running"


def run():
    app.run(host='0.0.0.0', port=8080)


def keep_alive():
    t = Thread(target=run)
    t.start()

keep_alive()

print("Bot Started...")
bot.infinity_polling()
