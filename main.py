import os
import datetime
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# ========= APKI CHEEZEIN LAGI HUI HAIN =========
BOT_TOKEN = "9095559212:AAGYeN4xzzhlteOCcliUYFcfCaEHfv8_LI0"

OWNER_ID = 8635272928
OWNER_USERNAME = "@JordanFx_551"

CHANNEL_ID = -1004456873702
CHANNEL_LINK = "https://t.me/c/4456873702/1005"
# ==============================================

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    try:
        msg_owner = f"NEW USER AYA HAI\nName: {user.first_name}\nUsername: @{user.username}\nID: {user.id}"
        await context.bot.send_message(chat_id=OWNER_ID, text=msg_owner)
    except:
        pass
    keyboard = [
        [InlineKeyboardButton("Account Management", callback_data="acc")],
        [InlineKeyboardButton("VIP Signals", callback_data="vip")],
        [InlineKeyboardButton("Contact Owner", callback_data="contact")],
    ]
    await update.message.reply_text(
        "Welcome to JordanFx ✅\n\nProfessional Account Management & VIP Signals\n\nNeeche se select karein:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "acc":
        await query.edit_message_text("Account Management\nMinimum: $500\nProfit Share: 50/50\nContact Owner: " + OWNER_USERNAME)
    elif query.data == "vip":
        await query.edit_message_text("VIP Signals\nMonthly: $50\nLifetime: $150\nContact Owner: " + OWNER_USERNAME)
    elif query.data == "contact":
        await query.edit_message_text("Owner se rabta karein: " + OWNER_USERNAME)

async def forward_to_owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    try:
        await context.bot.send_message(chat_id=OWNER_ID, text=f"Message from @{user.username} ({user.id}):\n{update.message.text}")
    except:
        pass
    await update.message.reply_text("Message Owner ko bhej diya gaya hai ✅")

async def morning_msg(context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.send_message(chat_id=CHANNEL_ID, text="Good Morning Traders! Ready raho, signals aane wale hain.\nJoin VIP: " + OWNER_USERNAME)
    except:
        pass

async def noon_msg(context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.send_message(chat_id=CHANNEL_ID, text="Account Management Available Hai, Profit Share 50/50\nContact: " + OWNER_USERNAME)
    except:
        pass

async def evening_msg(context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.send_message(chat_id=CHANNEL_ID, text="Big Movement Aane Wala Hai! VIP me join karo.\nContact: " + OWNER_USERNAME)
    except:
        pass

async def night_msg(context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.send_message(chat_id=CHANNEL_ID, text="Hello Members, Mujhe 7 Lucky Clients Chahiye, Loss Recover Karo.\nContact: " + OWNER_USERNAME)
    except:
        pass

async def post_init(app):
    app.job_queue.run_daily(morning_msg, time=datetime.time(hour=2, minute=0))
    app.job_queue.run_daily(noon_msg, time=datetime.time(hour=7, minute=0))
    app.job_queue.run_daily(evening_msg, time=datetime.time(hour=12, minute=0))
    app.job_queue.run_daily(night_msg, time=datetime.time(hour=17, minute=0))

def main():
    application = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(buttons))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_owner))
    print("Bot Started...")
    application.run_polling()

if __name__ == "__main__":
    import threading
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))).start()
    main()
