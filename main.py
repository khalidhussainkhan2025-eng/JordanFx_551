from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import datetime
from flask import Flask
import threading
import os
TOKEN = "9095559212:AAGLvkHNaI1r5P48I7EyidtVN8edN06X_jQ"
CHANNEL_ID = -1004456873702
BOT_USERNAME = "@JordanFx_551bot"
OWNER_USERNAME = "@JordanFx_551"
OWNER_ID = 8635272928
app_flask = Flask(__name__)
@app_flask.route('/')
def home():
    return "Bot is Running - Green Pips"
def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)
LANG = {
"en": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "Ok, How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily - Gold, Btc, Gbp, Euro", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. If You Are Going To Pay, Please Send Your Screenshot To My Owner Only. Owner: @JordanFx_551. My Owner Will Add You In VIP.", "loss": "Dont Worry, I Am Here To Help You. Your Loss Will Recover.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP? I Am With You, Dont Worry.", "closed": "Market Is Closed Today - Saturday / Sunday. Market Is Open Monday To Friday.", "waiting_restart": "Yes Brother, I Am Here, I Did Not Leave You. Now Lets Start Again. Tell Me, What Do You Want? Account Management Or VIP?", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory. If You Keep Trust, Send Your Details To My Owner And Earn Daily Good Profit.", "trust_ok": "Thank You Brother For Trusting Me. Give Your Details To My Owner So That He Can Start Your Work And You Can Earn Profit From Market. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work And You Can Earn Profit From Market. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"ar": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551. My Owner Will Add You In VIP.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here, I Did Not Leave You. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"fa": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here, I Did Not Leave You. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"es": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"vi": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"id": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"bn": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"fr": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"ja": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"ru": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"tr": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
"hu": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily.", "plan": "Select Your Plan", "payment": "Perfect! You Selected VIP. Send Screenshot To My Owner Only. Owner: @JordanFx_551.", "loss": "Dont Worry, I Am Here To Help You.", "other": "Ok Brother, Tell Me, What Do You Want? Account Management Or VIP?", "closed": "Market Is Closed Today - Saturday / Sunday.", "waiting_restart": "Yes Brother, I Am Here. Lets Start Again.", "trust": "This Work Is Done Only With Trust, Trust Is Always The Name Of Victory.", "trust_ok": "Thank You For Trusting Me. Give Your Details To My Owner. Owner: @JordanFx_551.", "details_owner": "Give Your Details To My Owner So That He Can Start Your Work. Owner: @JordanFx_551.", "go_owner": "Thank You So Much For Talking With Us. Inshallah We Will Give You Good Profit, With Trust. Owner: @JordanFx_551."},
}
user_lang = {}
user_state = {}
def get_text(user_id, key):
    lang = user_lang.get(user_id, "en")
    return LANG.get(lang, LANG["en"]).get(key, "")
def is_weekend():
    return datetime.datetime.now().weekday() >= 5
def main_keyboard(user_id):
    return InlineKeyboardMarkup([[InlineKeyboardButton(get_text(user_id, "acc_btn"), callback_data='acc')], [InlineKeyboardButton(get_text(user_id, "vip_btn"), callback_data='vip')]])
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    try:
        if user.id != OWNER_ID:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"NEW USER CAME Name: {user.first_name} Username: @{user.username} ID: {user.id}")
    except:
        pass
    keyboard = [[InlineKeyboardButton("English", callback_data='lang_en'), InlineKeyboardButton("Arabic", callback_data='lang_ar')], [InlineKeyboardButton("Persian", callback_data='lang_fa'), InlineKeyboardButton("Spanish", callback_data='lang_es')], [InlineKeyboardButton("Vietnamese", callback_data='lang_vi'), InlineKeyboardButton("Indonesian", callback_data='lang_id')], [InlineKeyboardButton("Bengali", callback_data='lang_bn'), InlineKeyboardButton("French", callback_data='lang_fr')], [InlineKeyboardButton("Japanese", callback_data='lang_ja'), InlineKeyboardButton("Russian", callback_data='lang_ru')], [InlineKeyboardButton("Turkish", callback_data='lang_tr'), InlineKeyboardButton("Hungarian", callback_data='lang_hu')]]
    await update.message.reply_text("Welcome To Green Pips Trading View Select Your Language", reply_markup=InlineKeyboardMarkup(keyboard))
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    user_id = q.from_user.id
    if data.startswith("lang_"):
        lang = data.replace("lang_", "")
        user_lang[user_id] = lang
        user_state[user_id] = "none"
        try:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"User Selected Language: {lang} User: @{q.from_user.username}")
        except:
            pass
        await q.message.reply_text(get_text(user_id, "welcome"), reply_markup=main_keyboard(user_id))
        return
    if data == "acc":
        user_state[user_id] = "waiting_equity"
        await q.message.reply_text(get_text(user_id, "equity_ask"))
    elif data == "vip":
        if is_weekend():
            await q.message.reply_text(get_text(user_id, "closed"))
            return
        user_state[user_id] = "vip_selected"
        await q.message.reply_text(get_text(user_id, "vip_info"))
        keyboard = [[InlineKeyboardButton("1 Month - 50$", callback_data='plan_1'), InlineKeyboardButton("6 Month - 110$", callback_data='plan_6')], [InlineKeyboardButton("1 Year - 160$", callback_data='plan_12'), InlineKeyboardButton("Lifetime - 220$", callback_data='plan_life')]]
        await q.message.reply_text(get_text(user_id, "plan"), reply_markup=InlineKeyboardMarkup(keyboard))
    elif data.startswith("plan_"):
        await q.message.reply_text(get_text(user_id, "payment"))
async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    text = update.message.text or ""
    low = text.lower().strip()
    state = user_state.get(user_id, "none")
    if "trust" in low or "bharosa" in low or "believe" in low or "how can i" in low or "kaise" in low or "scam" in low or "fake" in low or "fraud" in low or "cheat" in low:
        user_state[user_id] = "waiting_trust_ok"
        await update.message.reply_text(get_text(user_id, "trust"))
        return
    if "going to owner" in low or "owner ke paas" in low or "ja raha" in low or "owner" in low:
        user_state[user_id] = "none"
        await update.message.reply_text(get_text(user_id, "go_owner"))
        return
    if state == "waiting_trust_ok":
        if "ok" in low or "yes" in low or "theek" in low or "thik" in low or "good" in low or "i trust" in low:
            user_state[user_id] = "none"
            await update.message.reply_text(get_text(user_id, "trust_ok"))
            return
        else:
            await update.message.reply_text(get_text(user_id, "trust"))
            return
    if state == "waiting_equity":
        try:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"Equity Told User: @{update.message.from_user.username} Equity: {text}")
        except:
            pass
        await update.message.reply_text(get_text(user_id, "profit"))
        user_state[user_id] = "waiting_ok"
        return
    if state == "waiting_ok":
        if "ok" in low or "yes" in low or "okay" in low:
            await update.message.reply_text(get_text(user_id, "broker_ask"))
            user_state[user_id] = "waiting_broker"
        else:
            await update.message.reply_text(get_text(user_id, "profit"))
        re
