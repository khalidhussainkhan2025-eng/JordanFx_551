import os
import asyncio
from flask import Flask
from telegram import Update
from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup
from telegram.ext import Application
from telegram.ext import CommandHandler
from telegram.ext import CallbackQueryHandler
from telegram.ext import ContextTypes
from telegram.ext import MessageHandler
from telegram.ext import filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz

BOT_TOKEN = "9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID = 8635272928
CHANNEL_ID = -1001234567890
VERSION = "V8-CHECKED"

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running V8!"

LANGS = {}
LANGS["en"] = "English"
LANGS["ar"] = "Arabic"
LANGS["fa"] = "Persian"
LANGS["es"] = "Spanish"
LANGS["vi"] = "Vietnamese"
LANGS["id"] = "Indonesian"
LANGS["bn"] = "Bengali"
LANGS["fr"] = "French"
LANGS["ja"] = "Japanese"
LANGS["ru"] = "Russian"
LANGS["tr"] = "Turkish"
LANGS["hu"] = "Hungarian"
LANGS["hi"] = "Hindi"

T = {}
for _k in LANGS:
    T[_k] = {}

def A(l, k, v):
    T[l][k] = v

# EN
A("en", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("en", "choose_service", "Thank You Bro\nWhich service?")
A("en", "acc_btn", "Account Management")
A("en", "vip_btn", "VIP Premium Signals")
A("en", "acc_welcome", "Welcome Bro\nEquity Kitni Hai?")
A("en", "broker_q", "Equity: {v}\nProfit 50/50\nBroker Kaun Sa?")
A("en", "details_q", "Broker: {v}\nDetails Bhejo")
A("en", "waiting", "Okay Bro, Wait Kar Raha Hoon...")
A("en", "reminder", "Bro, Account Management Select Kiya\nChup Kyun Ho?")
A("en", "trust", "Bro, Believe Me\nType - I Trust You")
A("en", "acc_done", "Thanks Bro\nOwner Se Baat Karo\nOwner: @JordanFx_551")
A("en", "owner_btn", "Contact Owner")
A("en", "vip_welcome", "VIP Welcome\nDaily 3-5 Signal\n1M $50, 6M $110\n1Y $170, Life $230")
A("en", "vip_pay", "Plan: {v}\nOwner Se Baat Karo")
A("en", "vip_done", "Thanks\nOwner Se Contact Karo\nOwner: @JordanFx_551")
A("en", "general", "Type /start")

# AR
A("ar", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("ar", "choose_service", "Shukran Bro\nAy Khidma?")
A("ar", "acc_btn", "Idarat Al-Hisab")
A("ar", "vip_btn", "Isharat VIP")
A("ar", "acc_welcome", "Welcome Bro\nRas Mal Kitna?")
A("ar", "broker_q", "Ras Mal: {v}\nProfit 50/50\nWasit Kaun Sa?")
A("ar", "details_q", "Wasit: {v}\nTafasil Bhejo")
A("ar", "waiting", "Ana Fi Intizarak...")
A("ar", "reminder", "Bro, Idarat Select Kiya\nSamit Kyun Ho?")
A("ar", "trust", "Bro, Saddiqni\nProfessional Kaam")
A("ar", "acc_done", "Shukran\nMalik Se Baat Karo\nOwner: @JordanFx_551")
A("ar", "owner_btn", "Contact Malik")
A("ar", "vip_welcome", "VIP Welcome\nDaily 3-5 Isharat\n1M $50, 6M $110\n1Y $170, Life $230")
A("ar", "vip_pay", "Plan: {v}\nMalik Se Baat Karo")
A("ar", "vip_done", "Shukran\nMalik Se Contact Karo\nOwner: @JordanFx_551")
A("ar", "general", "Type /start")

# FA
A("fa", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("fa", "choose_service", "Mamnoon Bro\nKodam Service?")
A("fa", "acc_btn", "Modiriyat Hesab")
A("fa", "vip_btn", "Signal VIP")
A("fa", "acc_welcome", "Welcome Bro\nMojudi Cheghadr?")
A("fa", "broker_q", "Mojudi: {v}\nProfit 50/50\nBroker Kodam?")
A("fa", "details_q", "Broker: {v}\nJoziyat Beferest")
A("fa", "waiting", "Montazer Hastam...")
A("fa", "reminder", "Bro, Modiriyat Select Kardi\nChera Saket?")
A("fa", "trust", "Bro, Etemad Kon\nHerfei Kaam")
A("fa", "acc_done", "Mamnoon\nMalek Se Baat Karo\nOwner: @JordanFx_551")
A("fa", "owner_btn", "Contact Malek")
A("fa", "vip_welcome", "VIP Welcome\nRoz 3-5 Signal\n1M $50, 6M $110\n1Y $170, Life $230")
A("fa", "vip_pay", "Plan: {v}\nMalek Se Baat Karo")
A("fa", "vip_done", "Mamnoon\nMalek Se Contact Karo\nOwner: @JordanFx_551")
A("fa", "general", "Type /start")

# ES
A("es", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("es", "choose_service", "Gracias Bro\nQue Servicio?")
A("es", "acc_btn", "Gestion De Cuenta")
A("es", "vip_btn", "Senales VIP")
A("es", "acc_welcome", "Welcome Bro\nEquity Cuanto?")
A("es", "broker_q", "Equity: {v}\nReparto 50/50\nBroker Que Usas?")
A("es", "details_q", "Broker: {v}\nDatos Envia")
A("es", "waiting", "Te Estoy Esperando...")
A("es", "reminder", "Bro, Gestion Select Kiya\nSilencio Kyun?")
A("es", "trust", "Bro, Creeme\nTrabajo Profesional")
A("es", "acc_done", "Gracias\nOwner Se Habla Karo\nOwner: @JordanFx_551")
A("es", "owner_btn", "Contactar Owner")
A("es", "vip_welcome", "VIP Bienvenido\nDiario 3-5 Senales\n1M $50, 6M $110\n1Y $170, Vida $230")
A("es", "vip_pay", "Plan: {v}\nOwner Se Habla Karo")
A("es", "vip_done", "Gracias\nOwner Se Contacta Karo\nOwner: @JordanFx_551")
A("es", "general", "Escribe /start")

# VI
A("vi", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("vi", "choose_service", "Cam On Bro\nDich Vu Nao?")
A("vi", "acc_btn", "Quan Ly Tai Khoan")
A("vi", "vip_btn", "Tin Hieu VIP")
A("vi", "acc_welcome", "Welcome Bro\nVon Bao Nhieu?")
A("vi", "broker_q", "Von: {v}\nChia 50/50\nBroker Nao?")
A("vi", "details_q", "Broker: {v}\nThong Tin Gui")
A("vi", "waiting", "Toi Dang Doi...")
A("vi", "reminder", "Bro, Quan Ly Select Kiya\nIm Lang Kyun?")
A("vi", "trust", "Bro, Hay Tin Toi\nChuyen Nghiep")
A("vi", "acc_done", "Cam On\nOwner Se Baat Karo\nOwner: @JordanFx_551")
A("vi", "owner_btn", "Lien He Owner")
A("vi", "vip_welcome", "VIP Chao Mung\nHang Ngay 3-5 Tin Hieu\n1T $50, 6T $110\n1N $170, Tron Doi $230")
A("vi", "vip_pay", "Goi: {v}\nOwner Se Baat Karo")
A("vi", "vip_done", "Cam On\nOwner Se Lien He Karo\nOwner: @JordanFx_551")
A("vi", "general", "Go /start")

# ID
A("id", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("id", "choose_service", "Terima Kasih Bro\nLayanan Apa?")
A("id", "acc_btn", "Manajemen Akun")
A("id", "vip_btn", "Sinyal VIP")
A("id", "acc_welcome", "Welcome Bro\nEquity Berapa?")
A("id", "broker_q", "Equity: {v}\nBagi 50/50\nBroker Apa?")
A("id", "details_q", "Broker: {v}\nDetail Kirim")
A("id", "waiting", "Saya Menunggu...")
A("id", "reminder", "Bro, Manajemen Select Kiya\nDiam Kyun?")
A("id", "trust", "Bro, Percaya Saya\nKerja Profesional")
A("id", "acc_done", "Terima Kasih\nOwner Se Bicara Karo\nOwner: @JordanFx_551")
A("id", "owner_btn", "Hubungi Owner")
A("id", "vip_welcome", "VIP Selamat Datang\nTiap Hari 3-5 Sinyal\n1B $50, 6B $110\n1T $170, Hidup $230")
A("id", "vip_pay", "Plan: {v}\nOwner Se Bicara Karo")
A("id", "vip_done", "Terima Kasih\nOwner Se Hubungi Karo\nOwner: @JordanFx_551")
A("id", "general", "Ketik /start")

# BN
A("bn", "welcome_lang", "Welcome Bro, Select Language")
A("bn", "choose_service", "Dhonnobad Bro, Kon Service?")
A("bn", "acc_btn", "Account Management")
A("bn", "vip_btn", "VIP Signals")
A("bn", "acc_welcome", "Welcome Bro, Equity Koto?")
A("bn", "broker_q", "Equity: {v}\nProfit 50/50\nKon Broker?")
A("bn", "details_q", "Broker: {v}\nDetails Pathan")
A("bn", "waiting", "Ami Wait Korchi")
A("bn", "reminder", "Tumi Account Select Korechile")
A("bn", "trust", "Biswas Rakhun, Professional Kaj")
A("bn", "acc_done", "Dhonnobad\nOwner Er Sathe Kotha Bolun\nOwner: @JordanFx_551")
A("bn", "owner_btn", "Contact Owner")
A("bn", "vip_welcome", "VIP Welcome\nDaily 3-5 Signal\n1M $50, 6M $110\n1Y $170, Life $230")
A("bn", "vip_pay", "Plan: {v}\nDhonnobad")
A("bn", "vip_done", "Dhonnobad\nOwner Se Contact Korun\nOwner: @JordanFx_551")
A("bn", "general", "Abar /start")

# FR
A("fr", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("fr", "choose_service", "Merci Bro\nQuel Service?")
A("fr", "acc_btn", "Gestion De Compte")
A("fr", "vip_btn", "Signaux VIP")
A("fr", "acc_welcome", "Welcome Bro\nEquity Combien?")
A("fr", "broker_q", "Equity: {v}\nPartage 50/50\nBroker Quel?")
A("fr", "details_q", "Broker: {v}\nDetails Envoie")
A("fr", "waiting", "Je T Attends...")
A("fr", "reminder", "Bro, Gestion Select Kiya\nSilencieux Kyun?")
A("fr", "trust", "Bro, Crois Moi\nTravail Pro")
A("fr", "acc_done", "Merci\nOwner Se Parle Karo\nOwner: @JordanFx_551")
A("fr", "owner_btn", "Contacter Owner")
A("fr", "vip_welcome", "VIP Bienvenue\nChaque Jour 3-5 Signaux\n1M $50, 6M $110\n1A $170, Vie $230")
A("fr", "vip_pay", "Plan: {v}\nOwner Se Parle Karo")
A("fr", "vip_done", "Merci\nOwner Se Contacte Karo\nOwner: @JordanFx_551")
A("fr", "general", "Tape /start")

# JA
A("ja", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("ja", "choose_service", "Arigato Bro\nDono Service?")
A("ja", "acc_btn", "Account Kanri")
A("ja", "vip_btn", "VIP Signal")
A("ja", "acc_welcome", "Welcome Bro\nEquity Ikura?")
A("ja", "broker_q", "Equity: {v}\nRieki 50/50\nBroker Dono?")
A("ja", "details_q", "Broker: {v}\nShosai Okutte")
A("ja", "waiting", "Matteiru Yo...")
A("ja", "reminder", "Bro, Kanri Select Kiya\nShizuka Kyun?")
A("ja", "trust", "Bro, Shinjite\nPro No Shigoto")
A("ja", "acc_done", "Arigato\nOwner To Hanashite\nOwner: @JordanFx_551")
A("ja", "owner_btn", "Owner Ni Renraku")
A("ja", "vip_welcome", "VIP Yokoso\nMainichi 3-5 Signal\n1K $50, 6K $110\n1N $170, Shogai $230")
A("ja", "vip_pay", "Plan: {v}\nOwner To Hanashite")
A("ja", "vip_done", "Arigato\nOwner Ni Renraku Shite\nOwner: @JordanFx_551")
A("ja", "general", "Type /start")

# RU
A("ru", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("ru", "choose_service", "Spasibo Bro\nKakuyu Uslugy?")
A("ru", "acc_btn", "Upravlenie Schetom")
A("ru", "vip_btn", "VIP Signaly")
A("ru", "acc_welcome", "Welcome Bro\nEquity Kakoy?")
A("ru", "broker_q", "Equity: {v}\nDelenie 50/50\nBroker Kakoy?")
A("ru", "details_q", "Broker: {v}\nDannye Prishli")
A("ru", "waiting", "Ya Zhdu Tebya...")
A("ru", "reminder", "Bro, Upravlenie Select Kiya\nMolchish Kyun?")
A("ru", "trust", "Bro, Pover Mne\nProf Rabota")
A("ru", "acc_done", "Spasibo\nOwner Se Pogovori Karo\nOwner: @JordanFx_551")
A("ru", "owner_btn", "Svyazatsya Owner")
A("ru", "vip_welcome", "VIP Dobro\nKazhdy Den 3-5 Signal\n1M $50, 6M $110\n1G $170, Navsegda $230")
A("ru", "vip_pay", "Plan: {v}\nOwner Se Pogovori Karo")
A("ru", "vip_done", "Spasibo\nOwner Se Svyazhis Karo\nOwner: @JordanFx_551")
A("ru", "general", "Napishi /start")

# TR
A("tr", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("tr", "choose_service", "Tesekkurler Bro\nHangi Hizmet?")
A("tr", "acc_btn", "Hesap Yonetimi")
A("tr", "vip_btn", "VIP Sinyaller")
A("tr", "acc_welcome", "Welcome Bro\nEquity Ne Kadar?")
A("tr", "broker_q", "Equity: {v}\nKar 50/50\nBroker Hangi?")
A("tr", "details_q", "Broker: {v}\nBilgi Gonder")
A("tr", "waiting", "Seni Bekliyorum...")
A("tr", "reminder", "Bro, Yonetim Select Kiya\nSessiz Kyun?")
A("tr", "trust", "Bro, Bana Inan\nProfesyonel Calisma")
A("tr", "acc_done", "Tesekkurler\nOwner Ile Konus\nOwner: @JordanFx_551")
A("tr", "owner_btn", "Owner Ile Iletisim")
A("tr", "vip_welcome", "VIP Hos Geldin\nHer Gun 3-5 Sinyal\n1A $50, 6A $110\n1Y $170, Omur $230")
A("tr", "vip_pay", "Plan: {v}\nOwner Ile Konus")
A("tr", "vip_done", "Tesekkurler\nOwner Ile Iletisime Gec\nOwner: @JordanFx_551")
A("tr", "general", "Yaz /start")

# HU
A("hu", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("hu", "choose_service", "Koszonon Bro\nMelyik Szolgaltatas?")
A("hu", "acc_btn", "Szamlakezeles")
A("hu", "vip_btn", "VIP Jelek")
A("hu", "acc_welcome", "Welcome Bro\nEquity Mennyi?")
A("hu", "broker_q", "Equity: {v}\nProfit 50/50\nBroker Melyik?")
A("hu", "details_q", "Broker: {v}\nAdatokat Kuld")
A("hu", "waiting", "Varlak...")
A("hu", "reminder", "Bro, Szamlakezeles Select Kiya\nHallgatsz Kyun?")
A("hu", "trust", "Bro, Higgy Nekem\nProfi Munka")
A("hu", "acc_done", "Koszonon\nOwneremmel Beszelj\nOwner: @JordanFx_551")
A("hu", "owner_btn", "Kapcsolat Owner")
A("hu", "vip_welcome", "VIP Udv\nNaponta 3-5 Jel\n1H $50, 6H $110\n1E $170, Orokre $230")
A("hu", "vip_pay", "Terv: {v}\nOwneremmel Beszelj")
A("hu", "vip_done", "Koszonon\nOwneremmel Kapcsolat\nOwner: @JordanFx_551")
A("hu", "general", "Ird /start")

# HI
A("hi", "welcome_lang", "Welcome To Green Pips\n\nBro, Select Language")
A("hi", "choose_service", "Dhanyawad Bro\nKaun Si Service?")
A("hi", "acc_btn", "Account Management")
A("hi", "vip_btn", "VIP Signals")
A("hi", "acc_welcome", "Welcome Bro\nEquity Kitni Hai?")
A("hi", "broker_q", "Equity: {v}\nProfit 50/50\nBroker Kaun Sa?")
A("hi", "details_q", "Broker: {v}\nDetails Bhejo")
A("hi", "waiting", "Main Wait Kar Raha Hoon...")
A("hi", "reminder", "Bro, Account Select Kiya\nKhamosh Kyun Ho?")
A("hi", "trust", "Bro, Bharosa Rakhiye\nProfessional Kaam")
A("hi", "acc_done", "Dhanyawad\nOwner Se Baat Karo\nOwner: @JordanFx_551")
A("hi", "owner_btn", "Contact Owner")
A("hi", "vip_welcome", "VIP Welcome\nRoz 3-5 Signal\n1M $50, 6M $110\n1S $170, Life $230")
A("hi", "vip_pay", "Plan: {v}\nOwner Se Baat Karo")
A("hi", "vip_done", "Dhanyawad\nOwner Se Contact Karo\nOwner: @JordanFx_551")
A("hi", "general", "Likho /start")

def txt(lang, key):
    d = T.get(lang)
    if d is None:
        d = T["en"]
    return d.get(key, T["en"].get(key, ""))

M1 = "Good Morning Friends\nReady? New Signal Soon"
M2 = "Account Management Available\nOwner: @JordanFx_551"
M3 = "Attention Traders\nBig News Coming\nOwner: @JordanFx_551"
M4 = "Market Running Well Today\nOwner: @JordanFx_551"
M5 = "Good Night Friends\nTomorrow Trade Again"
M6 = "Happy Weekend Friends"
M7 = "Happy Sunday\nTonight Market Open\nOwner: @JordanFx_551"

async def send_channel(bot, text):
    try:
        await bot.bot.send_message(chat_id=CHANNEL_ID, text=text)
    except Exception as e:
        print(e)

def lang_keyboard():
    kb = []
    items = list(LANGS.items())
    for i in range(0, len(items), 2):
        row = []
        row.append(InlineKeyboardButton(items[i][1], callback_data="lang_" + items[i][0]))
        if i + 1 < len(items):
            row.append(InlineKeyboardButton(items[i+1][1], callback_data="lang_" + items[i+1][0]))
        kb.append(row)
    return InlineKeyboardMarkup(kb)

async def send_reminder(bot, chat_id, lang):
    await asyncio.sleep(3600)
    try:
        await bot.send_message(chat_id=chat_id, text=txt(lang, "reminder"))
    except Exception as e:
        print(e)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    UD = context.user_data
    UD.clear()
    UD["step"] = "wait_lang"
    await update.message.reply_text(txt("en", "welcome_lang") + "\n\n" + VERSION, reply_markup=lang_keyboard())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    UD = context.user_data
    lang = UD.get("lang", "en")
    if data.startswith("lang_"):
        nl = data.split("_", 1)[1].strip()
        if nl in T:
            lang = nl
        else:
            lang = "en"
        UD["lang"] = lang
        kb = []
        kb.append([InlineKeyboardButton(txt(lang, "acc_btn"), callback_data="svc_acc")])
        kb.append([InlineKeyboardButton(txt(lang, "vip_btn"), callback_data="svc_vip")])
        await q.message.reply_text(txt(lang, "choose_service"), reply_markup=InlineKeyboardMarkup(kb))
    elif data == "svc_acc":
        UD["step"] = "equity"
        await q.message.reply_text(txt(lang, "acc_welcome"))
    elif data == "svc_vip":
        UD["step"] = "vip"
        await q.message.reply_text(txt(lang, "vip_welcome"))

async def on_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    UD = context.user_data
    lang = UD.get("lang", "en")
    step = UD.get("step")
    text = (update.message.text or "").strip()
    if not step:
        return
    if step == "equity":
        UD["equity"] = text
        UD["step"] = "broker_wait"
        await update.message.reply_text(txt(lang, "broker_q").format(v=text))
        return
    if step == "broker_wait":
        UD["broker"] = text
        UD["step"] = "details"
        await update.message.reply_text(txt(lang, "details_q").format(v=text))
        cid = update.message.chat_id
        asyncio.create_task(send_reminder(context.bot, cid, lang))
        return
    if step == "details":
        UD["step"] = "wait_trust"
        await update.message.reply_text(txt(lang, "waiting"))
        return
    if step == "wait_trust":
        UD["step"] = "trust_yes"
        await update.message.reply_text(txt(lang, "trust"))
        return
    if step == "trust_yes":
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await update.message.reply_text(txt(lang, "acc_done"), reply_markup=InlineKeyboardMarkup(kb))
        try:
            msg = "New Client\nUser: @" + str(update.message.from_user.username) + "\nEquity: " + str(UD.get("equity")) + "\nBroker: " + str(UD.get("broker")) + "\nLang: " + lang
            await context.bot.send_message(OWNER_ID, msg)
        except Exception:
            pass
        UD["step"] = "done"
        return
    if step == "vip":
        UD["plan"] = text
        UD["step"] = "vip_done"
        await update.message.reply_text(txt(lang, "vip_pay").format(v=text))
        return
    if step == "vip_done":
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await update.message.reply_text(txt(lang, "vip_done"), reply_markup=InlineKeyboardMarkup(kb))
        try:
            msg2 = "New VIP\nUser: @" + str(update.message.from_user.username) + "\nPlan: " + str(UD.get("plan")) + "\nLang: " + lang
            await context.bot.send_message(OWNER_ID, msg2)
        except Exception:
            pass
        UD["step"] = "done"
        return
    return

async def post_init(bot):
    tz = pytz.timezone("Asia/Karachi")
    sc = AsyncIOScheduler(timezone=tz)
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M1)), 'cron', hour=6, minute=30, day_of_week='mon,tue,wed,thu,fri')
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M2)), 'cron', hour=12, minute=0, day_of_week='mon,tue,wed,thu,fri')
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M3)), 'cron', hour=14, minute=0, day_of_week='mon,tue,wed,thu,fri')
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M4)), 'cron', hour=18, minute=0, day_of_week='mon,tue,wed,thu,fri')
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M5)), 'cron', hour=23, minute=0, day_of_week='mon,tue,wed,thu,fri')
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M6)), 'cron', hour=10, minute=0, day_of_week='sat')
    sc.add_job(lambda: asyncio.create_task(send_channel(bot, M7)), 'cron', hour=15, minute=0, day_of_week='sun')
    sc.start()

def main():
    import threading
    port = int(os.environ.get("PORT", 10000))
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=port), daemon=True).start()
    bot = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CallbackQueryHandler(on_button))
    bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_msg))
    bot.run_polling()

if __name__ == "__main__":
    main()
