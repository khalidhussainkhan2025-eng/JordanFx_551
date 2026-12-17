from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import datetime, os
from flask import Flask
import threading

TOKEN = os.environ.get("9095559212",AAEututzZByEHz6RKB91BB62YZ9uLT_ftrc")
CHANNEL_ID = "@JordanFx_551"
BOT_USERNAME = "@JordanFx_551bot"
OWNER_USERNAME = "@JordanFx_551"

app_flask = Flask(__name__)
@app_flask.route('/')
def home():
    return "Bot is Running"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Account Management Service", callback_data='acc')],
        [InlineKeyboardButton("Vip Premium Signals", callback_data='vip')]
    ]
    await update.message.reply_text("Welcome to Green Pips Trading View | Select your service", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    if data == "acc":
        keyboard = [[InlineKeyboardButton("300$", callback_data='eq_300'), InlineKeyboardButton("500$", callback_data='eq_500')],
                    [InlineKeyboardButton("1000$", callback_data='eq_1000'), InlineKeyboardButton("2000$", callback_data='eq_2000')],
                    [InlineKeyboardButton("3000$", callback_data='eq_3000'), InlineKeyboardButton("5000$", callback_data='eq_5000')],
                    [InlineKeyboardButton("10000$", callback_data='eq_10000')]]
        await q.message.reply_text("Thank you so much, how much is your account equity?", reply_markup=InlineKeyboardMarkup(keyboard))
    elif data.startswith("eq_"):
        await q.message.reply_text("Ok profit share 50 / 50")
        keyboard = [[InlineKeyboardButton("Exness", callback_data='br_Exness'), InlineKeyboardButton("Xm", callback_data='br_Xm')],
                    [InlineKeyboardButton("Justmarkets", callback_data='br_Just'), InlineKeyboardButton("Other Broker", callback_data='br_Other')]]
        await q.message.reply_text("Which broker do you use?", reply_markup=InlineKeyboardMarkup(keyboard))
    elif data.startswith("br_"):
        await q.message.reply_text("Ok send me account details, I'll start work")
        await q.message.reply_text("Ok thanks, I am waiting for you")
    elif data == "vip":
        await q.message.reply_text("Ok, our team provides 3 to 5 signals daily - Gold, Btc, Eur, Gbp")
        keyboard = [[InlineKeyboardButton("1 Month - 50$", callback_data='plan_1'), InlineKeyboardButton("6 Month - 110$", callback_data='plan_6')],
                    [InlineKeyboardButton("1 Year - 160$", callback_data='plan_12'), InlineKeyboardButton("Lifetime - 210$", callback_data='plan_life')]]
        await q.message.reply_text("Select your plan", reply_markup=InlineKeyboardMarkup(keyboard))
    elif data.startswith("plan_"):
        await q.message.reply_text("Ok fast send me payment, I am waiting your screenshot")

async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "loss" in text or "lose" in text:
        await update.message.reply_text("Don't worry, I am here to help you. Your loss will recover. Please send screenshot of your open trades and send me account details.")
    else:
        await update.message.reply_text("Ok thanks, I am waiting for you")

async def msg_7am(context: ContextTypes.DEFAULT_TYPE):
    msg = "⏰ Guys, ready? New signals coming soon 🚀\n\nGood morning, my all members ☀️\nWake up, be ready, today signals are coming 🔥\n\nKeep your account ready 📱\n\n📩 Contact: " + BOT_USERNAME
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

async def msg_10am(context: ContextTypes.DEFAULT_TYPE):
    msg = "✨ Account management service ✨\n\nYour account, our responsibility 💚\n\nAre you tired of loss? 😔\nDon't worry - we will recover it, InshaAllah. 🤲\n\n💰 Minimum deposit:\n▪️ 300$ | 500$ | 1000$ 📈\n▪️ 2000$ | 3000$ | 5000$ 💎\n▪️ 10000$ 👑\n\n✅ Daily safe trading 🛡️\n✅ 50 / 50 profit share 🤝\n✅ Full account safety 🔒\n\n📩 Contact now: " + BOT_USERNAME + "\n👤 Owner: " + OWNER_USERNAME
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

async def msg_1pm(context: ContextTypes.DEFAULT_TYPE):
    msg = "💚 My all members, why are you silent? 💚\n\nCome, I will give you full help 🤝\nYou are not alone, I am with you. 🫂\n\nYour loss is my loss 😔\nYour profit is my happiness 😊\n\n🍀 Today 7 lucky clients 🍀\nToday 7 lucky clients will get special help 🎁\nAccount recovery + vip signals free 🔥\n\nMessage fast, only 7 seats are left ⏰\n\n📩 Contact: " + BOT_USERNAME + "\n👤 Owner: " + OWNER_USERNAME
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

async def msg_4pm(context: ContextTypes.DEFAULT_TYPE):
    msg = "📰 Big news is coming soon 📰\n\nGood news is coming very fast ⏰\nMarket will move very fast today 📈\nStay ready, stay alert 👀\n\nDon't trade without proper signal ⚠️\nBig move is coming, be prepared 🔥\n\nJoin vip for live news + signals 💎\nMessage fast for vip access 🚀\n\n📩 Contact: " + BOT_USERNAME + "\n👤 Owner: " + OWNER_USERNAME
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

async def post_init(app):
    app.job_queue.run_daily(msg_7am, time=datetime.time(hour=2, minute=0))
    app.job_queue.run_daily(msg_10am, time=datetime.time(hour=5, minute=0))
    app.job_queue.run_daily(msg_1pm, time=datetime.time(hour=8, minute=0))
    app.job_queue.run_daily(msg_4pm, time=datetime.time(hour=11, minute=0))

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    app = Application.builder().token(TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    app.run_polling()
