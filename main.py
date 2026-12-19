import os
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# 👇 1. چابی - پوری ایک لائن میں، : سمیت 👇
BOT_KEY = "9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"

# 👇 2. ٹوکن - وہی پوری چابی، دوبارہ ایک لائن میں 👇
BOT_TOKEN = "9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"

OWNER_ID = 8635272928
OWNER_USERNAME = "@JordanFx_551"

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"

LANGS = {"en": "English", "ar": "Arabic", "fa": "Persian", "es": "Spanish", "vi": "Vietnamese", "id": "Indonesian", "bn": "Bengali", "fr": "French", "ja": "Japanese", "ru": "Russian", "tr": "Turkish", "hu": "Hungarian"}

T = {
"en": {
 "welcome": "Most Welcome To Green Pips Trading View\n\nSelect Your Language",
 "choose_service": "Okay\n\nWhich service do you want?\n1. Account Management Service\n2. VIP Premium Signals",
 "acc_btn": "Account Management",
 "vip_btn": "VIP Premium Signals",
 "acc_welcome": "Most Welcome\n\nHow Much Is Your Account Equity?",
 "profit": "Okay\nYour Equity: {v}\n\nProfit Share Will Be 50 / 50\n\nDo you agree?",
 "broker_q": "Okay\n\nWhich Broker Are You Using?\nPlease type your broker name.",
 "details_q": "Okay\nBroker: {v}\n\nThank You. Owner Will Contact You.",
 "waiting": "Okay\nYour info sent to Owner. Owner will discuss with you.",
 "trust": "This platform is done with trust, and victory comes only with trust.",
 "trust_btn": "I Trust You",
 "wait_btn": "Okay, Wait",
 "trust_q_btn": "How Can I Trust You?",
 "acc_done": "Thank You For Trusting Me. I Am Grateful To You From My Heart. Please Contact Our Team. Owner: @JordanFx_551",
 "vip_welcome": "Most Welcome\n\nVIP Premium Signals:\nDaily 3 to 5 Signals Provided\n\n1 Month - $50\n6 Months - $110\n1 Year - $160\nLifetime - $230",
 "vip_pay": "Okay\nYour Plan: {v}\n\nPlease Send Your Payment. After payment, send screenshot here.",
 "vip_wait": "Okay\nI am waiting for you...",
 "trust_vip": "Thank You For Trusting Me And My Team. We Are Grateful To You From Our Heart.",
 "okay_btn": "Okay",
 "pay_btn": "Okay, I Will Send Payment",
 "vip_done": "Thank You So Much. Your Screenshot Has Been Sent To My Owner. I Am In Contact With You. Thank You For Trusting Me And My Team, We Are Grateful To You From Our Heart. Owner: @JordanFx_551",
 "general": "Message sent to Owner. Please type /start to start again."
}
}

def txt(lang, key):
    return T.get(lang, T["en"]).get(key, T["en"].get(key, ""))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton(v, callback_data=f"lang_{k}")] for k, v in LANGS.items()]
    await update.message.reply_text(txt("en", "welcome"), reply_markup=InlineKeyboardMarkup(kb))

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    lang = context.user_data.get("lang", "en")
    if data.startswith("lang_"):
        lang = data.split("_")[1]
        if lang not in T:
            lang = "en"
        context.user_data["lang"] = lang
        kb = [[InlineKeyboardButton(txt(lang, "acc_btn"), callback_data="svc_acc"), InlineKeyboardButton(txt(lang, "vip_btn"), callback_data="svc_vip")]]
        await q.edit_message_text(txt(lang, "choose_service"), reply_markup=InlineKeyboardMarkup(kb))
    elif data == "svc_acc":
        context.user_data["step"] = "equity"
        await q.edit_message_text(txt(lang, "acc_welcome"))
    elif data == "svc_vip":
        context.user_data["step"] = "vip"
        await q.edit_message_text(txt(lang, "vip_welcome"))
    elif data == "agree":
        context.user_data["step"] = "broker"
        await q.edit_message_text(txt(lang, "broker_q"))
    elif data == "trust_q":
        await q.edit_message_text(txt(lang, "trust"))
    elif data == "trust_yes":
        await q.edit_message_text(txt(lang, "acc_done"))

async def on_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "en")
    step = context.user_data.get("step")
    text = update.message.text or ""
    if step == "equity":
        context.user_data["equity"] = text
        context.user_data["step"] = "agree"
        kb = [[InlineKeyboardButton(txt(lang, "okay_btn"), callback_data="agree")]]
        await update.message.reply_text(txt(lang, "profit").format(v=text), reply_markup=InlineKeyboardMarkup(kb))
    elif step == "broker":
        context.user_data["broker"] = text
        context.user_data["step"] = "done"
        await update.message.reply_text(txt(lang, "details_q").format(v=text))
        try:
            await context.bot.send_message(OWNER_ID, f"New Client\nUser: @{update.message.from_user.username}\nEquity: {context.user_data.get('equity')}\nBroker: {text}\nLang: {lang}")
        except Exception:
            pass
        await update.message.reply_text(txt(lang, "waiting"))
    elif step == "vip":
        context.user_data["step"] = "vip_wait"
        await update.message.reply_text(txt(lang, "vip_pay").format(v=text))
    elif step == "vip_wait":
        await update.message.reply_text(txt(lang, "vip_done"))
        try:
            await context.bot.send_message(OWNER_ID, f"New VIP Client\nUser: @{update.message.from_user.username}\nPlan: {text}")
        except Exception:
            pass
    else:
        await update.message.reply_text(txt(lang, "general"))

def main():
    import threading
    port = int(os.environ.get("PORT", 10000))
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=port), daemon=True).start()
    app_bot = Application.builder().token(BOT_TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CallbackQueryHandler(on_button))
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_msg))
    app_bot.run_polling()

if __name__ == "__main__":
    main()
