import os
import asyncio
import datetime
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

BOT_TOKEN = os.environ.get("9095559212","AAFDKCrxkWL18MWoubEYsl88BCZoWSsBMwU")
OWNER_ID = 8635272928
OWNER_USERNAME = "rounder.com"
CHANNEL_ID = -1004456873702

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"

LANGS = {"en":"English","ar":"Arabic","fa":"Persian","es":"Spanish","vi":"Vietnamese","id":"Indonesian","bn":"Bengali","fr":"French","ja":"Japanese","ru":"Russian","tr":"Turkish","hu":"Hungarian"}

T_EN = {
 "welcome_first": "Welcome To Green Pips Trading View\n\nHow Can I Help You?",
 "select_lang": "Please Select Your Language",
 "choose_service": "Okay\n\nWhich Service Do You Want?\n1. Account Management Service\n2. VIP Premium Signals",
 "acc_btn": "Account Management", "vip_btn": "VIP Premium Signals",
 "acc_welcome": "Most Welcome\n\nHow Much Is Your Account Equity?",
 "profit": "Okay\nYour Equity: {v}\n\nProfit Share Will Be 50 / 50\n\nDo You Agree?",
 "broker_q": "Okay\n\nWhich Broker Are You Using?\nPlease Type Your Broker Name.\nExample: Exness, JustMarkets, FBS, XM...",
 "details_q": "Okay\n\nPlease Send Me Your Account Details\n\nYour Equity And Broker Name?",
 "waiting": "Okay\nI Am Waiting For You...\nPlease Send Me Your Account Details. I Will Forward To My Owner.",
 "trust": "This Platform And This Service Is Done With Trust, And Victory Comes Only With Trust.\n\nWe Have Many Happy Clients. Your Account Is Safe With Us.\nOwner: @JordanFx_551",
 "trust_btn": "I Trust You", "wait_btn": "Okay, Wait", "trust_q_btn": "How Can I Trust You?",
 "acc_done": "Thank You So Much For Trusting Me And My Team.\n\nYour Details Have Been Sent To My Owner.\nMy Owner Will Discuss With You Further: @JordanFx_551",
 "vip_welcome": "Most Welcome\n\nVIP Premium Signals By Me And My Team:\nDaily 3 To 5 Signals Provided\nLike Gold, BTC, EUR/USD, GBP/USD, EUR/GBP, USD/JPY\nHigh Accuracy, With TP / SL\n\n1 Month - $50\n6 Months - $110\n1 Year - $160\nLifetime - $230\n\nPlease Select Your Plan:",
 "vip_pay": "Okay\nYour Plan: {v}\n\nPlease Contact Owner For Payment Details: @JordanFx_551\nAfter Payment, Send Screenshot Here.",
 "vip_wait": "Okay\nI Am Waiting For You...\nPlease Send Payment Screenshot To My Owner.",
 "trust_vip": "Thank You So Much For Trusting Me And My Team.\n\nThis Platform Is Done With Trust.\nOwner: @JordanFx_551",
 "okay_btn": "Okay", "pay_btn": "Okay, I Will Send Payment",
 "vip_done": "Thank You So Much For Trusting Me And My Team.\n\nYour Screenshot Has Been Sent To My Owner.",
 "general": "Message Sent To Owner\nPlease Type /start To Start Again.",
 "welcome": "Welcome! Bot is Live. Join For Learn: @JordanFx_551"
}

T = {}
for _c in LANGS:
    T[_c] = T_EN

def txt(lang, key):
    return T.get(lang, T["en"]).get(key, "")

user_lang = {}
user_step = {}

def lang_keyboard():
    buttons=[]; row=[]
    for code, name in LANGS.items():
        row.append(InlineKeyboardButton(name, callback_data=f"lang_{code}"))
        if len(row)==2:
            buttons.append(row); row=[]
    if row: buttons.append(row)
    return InlineKeyboardMarkup(buttons)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(txt("en","welcome_first"), reply_markup=lang_keyboard())

async def on_lang(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q=update.callback_query; await q.answer()
    lang=q.data.replace("lang_",""); user_lang[q.from_user.id]=lang
    kb=[[InlineKeyboardButton(txt(lang,"acc_btn"), callback_data="svc_acc"), InlineKeyboardButton(txt(lang,"vip_btn"), callback_data="svc_vip")]]
    await q.message.reply_text(txt(lang,"choose_service"), reply_markup=InlineKeyboardMarkup(kb))

async def on_service(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q=update.callback_query; await q.answer()
    lang=user_lang.get(q.from_user.id,"en")
    if q.data=="svc_acc":
        user_step[q.from_user.id]="acc_equity"
        await q.message.reply_text(txt(lang,"acc_welcome"))
    else:
        user_step[q.from_user.id]="vip_plan"
        await q.message.reply_text(txt(lang,"vip_welcome"))

async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid=update.effective_user.id; lang=user_lang.get(uid,"en"); step=user_step.get(uid,""); text=update.message.text or ""
    if step=="acc_equity":
        user_step[uid]="acc_broker"
        await update.message.reply_text(txt(lang,"profit").format(v=text))
        await update.message.reply_text(txt(lang,"broker_q"))
    elif step=="acc_broker":
        user_step[uid]="acc_details"
        await update.message.reply_text(txt(lang,"details_q"))
        await update.message.reply_text(txt(lang,"waiting"))
    elif step=="acc_details":
        user_step[uid]=""
        try:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"New Acc Mgmt Request from @{update.effective_user.username or uid} ({uid}): {text}")
        except Exception: pass
        await update.message.reply_text(txt(lang,"acc_done"))
    elif step=="vip_plan":
        await update.message.reply_text(txt(lang,"vip_pay").format(v=text))
        user_step[uid]=""
    else:
        await update.message.reply_text(txt(lang,"general"))

# ---- Channel Auto Messages ----
# Saturday 7:00 AM - Good Morning Happy Weekends To My All Friends
# Sunday 3:00 PM - Happy Sunday To My All Friends + Tonight Market Open
sent_dates = set()

async def channel_scheduler(bot):
    while True:
        try:
            now = datetime.datetime.now()
            weekday = now.weekday()  # Monday=0, Saturday=5, Sunday=6
            today_key = now.strftime("%Y-%m-%d-%H-%M")
            # Saturday 7:00 AM
            if weekday == 5 and now.hour == 7 and now.minute == 0 and f"sat-{now.date()}" not in sent_dates:
                sent_dates.add(f"sat-{now.date()}")
                await bot.send_message(chat_id=CHANNEL_ID, text="Good Morning Happy Weekends To My All Friends")
            # Sunday 3:00 PM
            if weekday == 6 and now.hour == 15 and now.minute == 0 and f"sun-{now.date()}" not in sent_dates:
                sent_dates.add(f"sun-{now.date()}")
                await bot.send_message(chat_id=CHANNEL_ID, text="Happy Sunday To My All Friends\n\nToday Tonight Market Will Be Open Running\nLast Please Contacts\n@JordanFx_551")
        except Exception:
            pass
        await asyncio.sleep(60)

async def post_init(app_bot):
    asyncio.create_task(channel_scheduler(app_bot.bot))

def run_flask():
    import threading
    port=int(os.environ.get("PORT",10000))
    app.run(host="0.0.0.0", port=port)

if __name__=="__main__":
    import threading
    threading.Thread(target=run_flask, daemon=True).start()
    app_bot=Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CallbackQueryHandler(on_lang, pattern="^lang_"))
    app_bot.add_handler(CallbackQueryHandler(on_service, pattern="^svc_"))
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))
    print("Bot Started...")
    app_bot.run_polling()
