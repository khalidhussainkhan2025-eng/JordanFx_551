from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import datetime, os
from flask import Flask
import threading

TOKEN = "9095559212:AAEututzZByEHz6RKB91BB62YZ9uLT_ftrc"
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

# 1 - 7 AM Pakistan - Ready Message
async def msg_7am(context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "⏰ Guys, ready? New signals coming soon 🚀\n\n"
        "Good morning, my all members ☀️\n"
        "Wake up, be ready, today signals are coming 🔥\n\n"
        "Keep your account ready 📱\n\n"
        f"📩 Contact: {BOT_USERNAME}"
    )
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

# 2 - 10 AM Pakistan - Account Management
async def msg_10am(context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "✨ Account management service ✨\n\n"
        "Your account, our responsibility 💚\n\n"
        "Are you tired of loss? 😔\n"
        "Don't worry - we will recover it, InshaAllah. 🤲\n\n"
        "💰 Minimum deposit:\n"
        "▪️ 300$ | 500$ | 1000$ 📈\n"
        "▪️ 2000$ | 3000$ | 5000$ 💎\n"
        "▪️ 10000$ 👑\n\n"
        "✅ Daily safe trading 🛡️\n"
        "✅ 50 / 50 profit share 🤝\n"
        "✅ Full account safety 🔒\n\n"
        f"📩 Contact now: {BOT_USERNAME}\n"
        f"👤 Owner: {OWNER_USERNAME}"
    )
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

# 3 - 1 PM Pakistan - Members Silent
async def msg_1pm(context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "💚 My all members, why are you silent? 💚\n\n"
        "Come, I will give you full help 🤝\n"
        "You are not alone, I am with you. 🫂\n\n"
        "Your loss is my loss 😔\n"
        "Your profit is my happiness 😊\n\n"
        "🍀 Today 7 lucky clients 🍀\n"
        "Today 7 lucky clients will get special help 🎁\n"
        "Account recovery + vip signals free 🔥\n\n"
        "Message fast, only 7 seats are left ⏰\n\n"
        f"📩 Contact: {BOT_USERNAME}\n"
        f"👤 Owner: {OWNER_USERNAME}"
    )
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

# 4 - 4 PM Pakistan - News
async def msg_4pm(context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📰 Big news is coming soon 📰\n\n"
        "Good news is coming very fast ⏰\n"
        "Market will move very fast today 📈\n"
        "Stay ready, stay alert 👀\n\n"
        "Don't trade without proper signal ⚠️\n"
        "Big move is coming, be prepared 🔥\n\n"
        "Join vip for live news + signals 💎\n"
        "Message fast for vip access 🚀\n\n"
        f"📩 Contact: {BOT_USERNAME}\n"
        f"👤 Owner: {OWNER_USERNAME}"
    )
    await context.bot.send_message(chat_id=CHANNEL_ID, text=msg)

async def post_init(app):
    app.job_queue.run_daily(msg_7am, time=datetime.time(hour=2, minute=0))   # 7 AM Pakistan
    app.job_queue.run_daily(msg_10am, time=datetime.time(hour=5, minute=0))  # 10 AM Pakistan
    app.job_queue.run_daily(msg_1pm, time=datetime.time(hour=8, minute=0))   # 1 PM Pakistan
    app.job_queue.run_daily(msg_4pm, time=datetime.time(hour=11, minute=0))  # 4 PM Pakistan

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    app = Application.builder().token(TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    app.run_polling()
