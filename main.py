import os
import asyncio
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz

BOT_TOKEN = "9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID = 8635272928
CHANNEL_ID = -1001234567890
OWNER_USERNAME = "@JordanFx_551"

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"

LANGS = {"en": "English", "ar": "Arabic", "fa": "Persian", "es": "Spanish", "vi": "Vietnamese", "id": "Indonesian", "bn": "Bengali", "fr": "French", "ja": "Japanese", "ru": "Russian", "tr": "Turkish", "hu": "Hungarian", "hi": "Hindi"}

T = {
"en": {
 "welcome": "Most Welcome To Green Pips Trading View ✨",
 "okay_thanks_btn": "Okay Thanks 🙏",
 "select_lang": "Brother, Which Language Is Yours? 🌍\nPlease Select Your Language",
 "choose_service": "Thank You For Choosing Me. 🙏\n\nHow Can I Help You?\n\nWhich service do you want?\n1. Account Management Service 💼\n2. VIP Premium Signals 👑",
 "acc_btn": "Account Management 💼",
 "vip_btn": "VIP Premium Signals 👑",
 "acc_welcome": "Most Welcome ✨\n\nThank You For Choosing Me.\nHow Can I Help You?\n\nHow Much Is Your Account Equity? 💰",
 "profit": "Okay 👍\nYour Equity: {v}\n\nNo Problem.\nProfit Share Will Be 50 / 50 🤝",
 "agree_btn": "Okay, Fine ✅",
 "details_q": "Okay 👍\n\nPlease Send Your Details. 📩",
 "wait_btn": "Okay, Wait ⏳",
 "waiting": "Okay\nI Am Waiting For You... ⏳",
 "trust_q_btn": "How Can I Trust You? 🤔",
 "trust": "Brother, Believe Me. 🤝 Me And My Team Do Professional Work And Earn Good Profit. 💰\n\nPlease Send Your Details. If You Want To Talk More, You Can Talk To My Owner And My Team.\n\nI Am Here To Give You Trust. Believe Me, Me And My Team Give Good Profit To People In Our Channel. If You Don't Believe, Join Our Channel And Check Our Signals And Performance Work. 📈",
 "trust_yes_btn": "Okay, I Talk To Your Owner ✅",
 "acc_done": "Thank You For Trusting Me And My Team. ❤️ We Are Grateful To You From Our Heart.\n\nNow You Can Talk To My Owner For More Discussion.\n\nOwner: @JordanFx_551",
 "owner_btn": "Contact Owner 📞",
 "vip_welcome": "Most Welcome To Green Pips Trading View VIP 👑✨\n\nMe And My Team Give Daily 3 To 5 Signals In Our VIP Channel. People Earn Good Profit. 💰\n\nSignals: Gold 🥇, BTC ₿, EUR 💶, GBP 💷 Available 24 Hours. ⏰\n\nIf You Want To Join VIP:\n1 Month - $50\n6 Months - $110\n1 Year - $170\nLifetime - $230\n\nTell Me Which One Do You Choose?",
 "vip_pay": "Okay 👍\nYour Plan: {v}\n\nThank You. ❤️\nNow You Can Talk To My Team And My Owner.\nIf You Want To Send Screenshot, Send It To My Owner. 📸",
 "pay_btn": "Okay ✅",
 "vip_done": "Thank You For Trusting Me And My Team. ❤️\n\nNow Please Contact My Owner. Send Your Screenshot To My Owner. 📸\n\nOwner: @JordanFx_551",
 "general": "Please type /start to start again."
},
"ar": {
 "welcome": "أهلاً وسهلاً بك في Green Pips Trading View ✨",
 "okay_thanks_btn": "حسناً شكراً 🙏",
 "select_lang": "أخي، ما هي لغتك؟ 🌍",
 "choose_service": "شكراً لاختيارك لي. 🙏\nكيف يمكنني مساعدتك؟\n1. إدارة الحساب 💼\n2. إشارات VIP 👑",
 "acc_btn": "إدارة الحساب 💼",
 "vip_btn": "إشارات VIP 👑",
 "acc_welcome": "أهلاً وسهلاً ✨\nشكراً لاختيارك لي.\nكم هو رأس مال حسابك؟ 💰",
 "profit": "حسناً 👍\nرأس مالك: {v}\nلا مشكلة.\nتقسيم الأرباح 50 / 50 🤝",
 "agree_btn": "حسناً، موافق ✅",
 "details_q": "حسناً 👍\nأرسل تفاصيلك من فضلك. 📩",
 "wait_btn": "حسناً، انتظر ⏳",
 "waiting": "حسناً\nأنا في انتظارك... ⏳",
 "trust_q_btn": "كيف أثق بك؟ 🤔",
 "trust": "أخي، صدقني. 🤝 أنا وفريقي نعمل باحترافية ونحقق ربحاً جيداً. 💰\nأرسل تفاصيلك. إذا أردت التحدث أكثر، يمكنك التحدث مع مالكي وفريقي.\nانضم إلى قناتنا وتحقق من إشاراتنا وأدائنا. 📈",
 "trust_yes_btn": "حسناً، سأتحدث مع مالكك ✅",
 "acc_done": "شكراً لثقتك بي وبفريقي. ❤️\nالآن يمكنك التحدث مع مالكي.\nالمالك: @JordanFx_551",
 "owner_btn": "اتصل بالمالك 📞",
 "vip_welcome": "أهلاً وسهلاً في VIP 👑✨\nأنا وفريقي نعطي يومياً 3 إلى 5 إشارات. 💰\nذهب 🥇، BTC ₿، EUR 💶، GBP 💷 متاحة 24 ساعة.\n1 شهر - $50\n6 أشهر - $110\n1 سنة - $170\nمدى الحياة - $230",
 "vip_pay": "حسناً 👍\nخطتك: {v}\nشكراً لك. ❤️\nالآن يمكنك التحدث مع فريقي ومالكي. أرسل لقطة الشاشة لمالكي. 📸",
 "pay_btn": "حسناً ✅",
 "vip_done": "شكراً لثقتك بي وبفريقي. ❤️\nاتصل بمالكي الآن. أرسل لقطة الشاشة لمالكي. 📸\nالمالك: @JordanFx_551",
 "general": "اكتب /start للبدء من جديد."
},
"fa": {
 "welcome": "به Green Pips Trading View خیلی خوش آمدید ✨",
 "okay_thanks_btn": "باشه ممنون 🙏",
 "select_lang": "برادر، زبان شما چیست؟ 🌍",
 "choose_service": "ممنون که من را انتخاب کردی. 🙏\nچطور میتوانم کمکت کنم؟\n1. مدیریت حساب 💼\n2. سیگنال VIP 👑",
 "acc_btn": "مدیریت حساب 💼",
 "vip_btn": "سیگنال VIP 👑",
 "acc_welcome": "خیلی خوش آمدید ✨\nممنون که من را انتخاب کردی.\nموجودی حساب شما چقدر است؟ 💰",
 "profit": "باشه 👍\nموجودی شما: {v}\nمشکلی نیست.\nتقسیم سود 50 / 50 🤝",
 "agree_btn": "باشه، قبول ✅",
 "details_q": "باشه 👍\nلطفا جزئیات خود را بفرستید. 📩",
 "wait_btn": "باشه، صبر کن ⏳",
 "waiting": "باشه\nمنتظر شما هستم... ⏳",
 "trust_q_btn": "چطور به شما اعتماد کنم؟ 🤔",
 "trust": "برادر، به من اعتماد کن. 🤝 من و تیمم کار حرفه‌ای می‌کنیم و سود خوب می‌گیریم. 💰\nجزئیات را بفرست. اگر می‌خواهی بیشتر صحبت کنی، با مالک و تیم من صحبت کن.\nبه کانال ما بپیوند و سیگنال‌ها و عملکرد ما را چک کن. 📈",
 "trust_yes_btn": "باشه، با مالکت صحبت می‌کنم ✅",
 "acc_done": "ممنون از اعتمادت به من و تیمم. ❤️\nحالا می‌توانی با مالکم صحبت کنی.\nمالک: @JordanFx_551",
 "owner_btn": "تماس با مالک 📞",
 "vip_welcome": "به VIP خوش آمدید 👑✨\nمن و تیمم روزانه 3 تا 5 سیگنال می‌دهیم. 💰\nطلا 🥇، BTC ₿، EUR 💶، GBP 💷 24 ساعته.\n1 ماه - $50\n6 ماه - $110\n1 سال - $170\nمادام العمر - $230",
 "vip_pay": "باشه 👍\nپلن شما: {v}\nممنون. ❤️\nحالا می‌توانی با تیم و مالکم صحبت کنی. اسکرین شات را به مالکم بفرست. 📸",
 "pay_btn": "باشه ✅",
 "vip_done": "ممنون از اعتمادت. ❤️\nحالا با مالکم تماس بگیر. اسکرین شات را به مالکم بفرست. 📸\nمالک: @JordanFx_551",
 "general": "برای شروع دوباره /start بنویس."
},
"hi": {
 "welcome": "Green Pips Trading View में आपका बहुत स्वागत है ✨",
 "okay_thanks_btn": "Okay Thanks 🙏",
 "select_lang": "Bhai, Aapki Kaun Si Language Hai? 🌍",
 "choose_service": "Mujhe Chunne Ke Liye Dhanyawad. 🙏\nMain Aapki Kya Madad Kar Sakta Hoon?\n1. Account Management 💼\n2. VIP Premium Signals 👑",
 "acc_btn": "Account Management 💼",
 "vip_btn": "VIP Premium Signals 👑",
 "acc_welcome": "Most Welcome ✨\nMujhe Chunne Ke Liye Dhanyawad.\nAapke Account Ki Equity Kitni Hai? 💰",
 "profit": "Okay 👍\nAapki Equity: {v}\nKoi Problem Nahi.\nProfit Share 50 / 50 Hoga 🤝",
 "agree_btn": "Okay, Fine ✅",
 "details_q": "Okay 👍\nApni Details Bhej Dijiye. 📩",
 "wait_btn": "Okay, Wait ⏳",
 "waiting": "Okay\nMain Aapka Wait Kar Raha Hoon... ⏳",
 "trust_q_btn": "Main Aap Par Kaise Bharosa Karoon? 🤔",
 "trust": "Bhai, Bharosa Rakhiye. 🤝 Main Aur Meri Team Professional Kaam Karte Hain Aur Achha Profit Kamate Hain. 💰\nApni Details Bhej Dijiye. Agar Aur Baat Karni Hai To Mere Owner Aur Team Se Baat Kijiye.\nHamare Channel Mein Join Karke Hamare Signals Aur Performance Check Kijiye. 📈",
 "trust_yes_btn": "Okay, Main Aapke Owner Se Baat Karta Hoon ✅",
 "acc_done": "Mujh Par Aur Meri Team Par Bharosa Karne Ke Liye Dhanyawad. ❤️\nAb Aap Mere Owner Se Baat Kar Sakte Hain.\nOwner: @JordanFx_551",
 "owner_btn": "Contact Owner 📞",
 "vip_welcome": "Green Pips Trading View VIP Mein Welcome 👑✨\nMain Aur Meri Team Roz 3 Se 5 Signals Dete Hain. 💰\nGold 🥇, BTC ₿, EUR 💶, GBP 💷 24 Ghante Available.\n1 Mahina - $50\n6 Mahina - $110\n1 Saal - $170\nLifetime - $230",
 "vip_pay": "Okay 👍\nAapka Plan: {v}\nDhanyawad. ❤️\nAb Aap Meri Team Aur Owner Se Baat Kar Sakte Hain. Screenshot Owner Ko Bhej Dijiye. 📸",
 "pay_btn": "Okay ✅",
 "vip_done": "Bharosa Karne Ke Liye Dhanyawad. ❤️\nAb Owner Se Contact Kijiye. Screenshot Owner Ko Bhejiye. 📸\nOwner: @JordanFx_551",
 "general": "Dobara shuru karne ke liye /start likhiye."
},
"bn": {
 "welcome": "Green Pips Trading View-এ আপনাকে স্বাগতম ✨",
 "okay_thanks_btn": "Okay Thanks 🙏",
 "select_lang": "ভাই, আপনার ভাষা কোনটি? 🌍",
 "choose_service": "আমাকে বেছে নেওয়ার জন্য ধন্যবাদ। 🙏\nআমি আপনাকে কিভাবে সাহায্য করতে পারি?\n1. Account Management 💼\n2. VIP Premium Signals 👑",
 "acc_btn": "Account Management 💼",
 "vip_btn": "VIP Premium Signals 👑",
 "acc_welcome": "Most Welcome ✨\nআমাকে বেছে নেওয়ার জন্য ধন্যবাদ।\nআপনার Account Equity কত? 💰",
 "profit": "Okay 👍\nআপনার Equity: {v}\nকোনো সমস্যা নেই।\nProfit Share 50 / 50 হবে 🤝",
 "agree_btn": "Okay, Fine ✅",
 "details_q": "Okay 👍\nআপনার Details পাঠান। 📩",
 "wait_btn": "Okay, Wait ⏳",
 "waiting": "Okay\nআমি আপনার জন্য অপেক্ষা করছি... ⏳",
 "trust_q_btn": "আমি আপনাকে কিভাবে বিশ্বাস করব? 🤔",
 "trust": "ভাই, বিশ্বাস রাখুন। 🤝 আমি এবং আমার টিম পেশাদার কাজ করি এবং ভালো লাভ করি। 💰\nআপনার Details পাঠান। আরও কথা বলতে চাইলে আমার Owner এবং টিমের সাথে কথা বলুন।\nআমাদের চ্যানেলে যোগ দিন এবং আমাদের Signals ও Performance দেখুন। 📈",
 "trust_yes_btn": "Okay, আমি আপনার Owner এর সাথে কথা বলব ✅",
 "acc_done": "আমাকে এবং আমার টিমকে বিশ্বাস করার জন্য ধন্যবাদ। ❤️\nএখন আপনি আমার Owner এর সাথে কথা বলতে পারেন।\nOwner: @JordanFx_551",
 "owner_btn": "Contact Owner 📞",
 "vip_welcome": "VIP-তে স্বাগতম 👑✨\nআমি এবং আমার টিম প্রতিদিন 3 থেকে 5টি Signal দিই। 💰\nGold 🥇, BTC ₿, EUR 💶, GBP 💷 24 ঘন্টা।\n1 মাস - $50\n6 মাস - $110\n1 বছর - $170\nLifetime - $230",
 "vip_pay": "Okay 👍\nআপনার Plan: {v}\nধন্যবাদ। ❤️\nএখন আপনি আমার টিম এবং Owner এর সাথে কথা বলতে পারেন। Screenshot Owner কে পাঠান। 📸",
 "pay_btn": "Okay ✅",
 "vip_done": "বিশ্বাস করার জন্য ধন্যবাদ। ❤️\nএখন Owner এর সাথে যোগাযোগ করুন। Screenshot Owner কে পাঠান। 📸\nOwner: @JordanFx_551",
 "general": "আবার শুরু করতে /start লিখুন।"
}
}
for _k in ["es", "vi", "id", "fr", "ja", "ru", "tr", "hu"]:
    T[_k] = T["en"]

MSG_630 = "☀️ Good Morning All My Friends ☀️ 🌅🙏\n\nAre You Ready? 💪🔥\nNew Signal Coming Soon... Stay Ready 🚀📈\n\nGreen Pips Trading View ✨"
MSG_12 = "💼 Account Management Service Available ✅💰📈\n\nIf Any Brother's Account Is Running In Loss, Contact Our Team. We Will Recover Your Loss. 🤝💪\n\nMinimum Deposit:\n💵 $300 | $500 | $1000 | $2000 | $3000 | $5000 | $10000 | $50000\n\nProfit Share 50 / 50 🤝\nContact Owner: @JordanFx_551 📞"
MSG_2PM = "⚠️ Attention Traders ⚠️🚨\n\nSome Big News Is Coming. Be Careful. 👀📉📈\n\nIf Your Account Is Stuck Or You Want To Manage Your Account, Contact Us. 🤝\n\n🍀 7 Lucky Clients Write HELP In Message. 🍀🎁 Our Team Will Help You. 🙏\n\nContact Owner: @JordanFx_551 📞"
MSG_6PM = "📈 Market Is Running Very Well Today 📈🔥💰\n\nIf Any Brother's Account Is Stuck, Contact Us Quickly. We Will Help You. 🤝\n\nGreen Pips Trading View ✨\nOwner: @JordanFx_551"
MSG_11PM = "🌙 Good Night My All Dear Friends 🌙😴💤\n\nTake Rest. ❤️ Tomorrow We Will Trade Again With Full Energy. 💪📈\n\nSweet Dreams 😴✨\nGreen Pips Trading View"
MSG_SAT = "🎉 Happy Weekend To My All Friends 🎉🥳\n\nHope You All Are Fine. ❤️🙏\nWe Will Enjoy Market On Coming Monday. 📈💰\n\nStay With Us. ✨\nGreen Pips Trading View"
MSG_SUN_3PM = "☀️ Happy Sunday To My All Friends ☀️🎉\n\nToday Night Market Will Be Open. 📈🔥\n\nMinimum Deposit:\n💵 $300 | $500 | $1000 | $2000 | $3000\n\nGet Ready For New Week. 💪🚀\nContact Owner: @JordanFx_551 📞"

async def send_channel(app_bot, text):
    try:
        await app_bot.bot.send_message(chat_id=CHANNEL_ID, text=text)
    except Exception as e:
        print(f"Channel send failed: {e}")

def txt(lang, key):
    return T.get(lang, T["en"]).get(key, T["en"].get(key, ""))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    kb = [[InlineKeyboardButton(txt("en", "okay_thanks_btn"), callback_data="welcome_ok")]]
    await update.message.reply_text(txt("en", "welcome"), reply_markup=InlineKeyboardMarkup(kb))

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    lang = context.user_data.get("lang", "en")
    if data == "welcome_ok":
        kb = [[InlineKeyboardButton(v, callback_data=f"lang_{k}")] for k, v in LANGS.items()]
        await q.edit_message_text(txt("en", "select_lang"), reply_markup=InlineKeyboardMarkup(kb))
    elif data.startswith("lang_"):
        lang = data.split("_")[1]
        if lang not in T: lang = "en"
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
        context.user_data["step"] = "details"
        await q.edit_message_text(txt(lang, "details_q"))
    elif data == "details_ok":
        context.user_data["step"] = "wait_trust"
        kb = [[InlineKeyboardButton(txt(lang, "wait_btn"), callback_data="wait_click")]]
        await q.edit_message_text(txt(lang, "waiting"), reply_markup=InlineKeyboardMarkup(kb))
    elif data == "wait_click":
        kb = [[InlineKeyboardButton(txt(lang, "trust_q_btn"), callback_data="trust_q")]]
        await q.edit_message_text(txt(lang, "waiting"), reply_markup=InlineKeyboardMarkup(kb))
    elif data == "trust_q":
        kb = [[InlineKeyboardButton(txt(lang, "trust_yes_btn"), callback_data="trust_yes")]]
        await q.edit_message_text(txt(lang, "trust"), reply_markup=InlineKeyboardMarkup(kb))
    elif data == "trust_yes":
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await q.edit_message_text(txt(lang, "acc_done"), reply_markup=InlineKeyboardMarkup(kb))
        try:
            await context.bot.send_message(OWNER_ID, f"New Account Management Client - TRUSTED\nUser: @{q.from_user.username}\nEquity: {context.user_data.get('equity')}\nLang: {lang}")
        except Exception: pass
        context.user_data["step"] = "done"
    elif data == "vip_pay_ok":
        context.user_data["step"] = "vip_wait"
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await q.edit_message_text(txt(lang, "vip_done"), reply_markup=InlineKeyboardMarkup(kb))
        try:
            await context.bot.send_message(OWNER_ID, f"New VIP Client\nUser: @{q.from_user.username}\nPlan: {context.user_data.get('plan')}\nLang: {lang}")
        except Exception: pass

async def on_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "en")
    step = context.user_data.get("step")
    text = update.message.text or ""
    if step == "equity":
        context.user_data["equity"] = text
        context.user_data["step"] = "agree"
        kb = [[InlineKeyboardButton(txt(lang, "agree_btn"), callback_data="agree")]]
        await update.message.reply_text(txt(lang, "profit").format(v=text), reply_markup=InlineKeyboardMarkup(kb))
    elif step == "details":
        kb = [[InlineKeyboardButton(txt(lang, "wait_btn"), callback_data="wait_click")]]
        await update.message.reply_text(txt(lang, "waiting"), reply_markup=InlineKeyboardMarkup(kb))
    elif step == "vip":
        context.user_data["plan"] = text
        context.user_data["step"] = "vip_pay"
        kb = [[InlineKeyboardButton(txt(lang, "pay_btn"), callback_data="vip_pay_ok")]]
        await update.message.reply_text(txt(lang, "vip_pay").format(v=text), reply_markup=InlineKeyboardMarkup(kb))
    elif step == "vip_wait":
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await update.message.reply_text(txt(lang, "vip_done"), reply_markup=InlineKeyboardMarkup(kb))
    else:
        await update.message.reply_text(txt(lang, "general"))

async def post_init(app_bot):
    tz = pytz.timezone("Asia/Karachi")
    scheduler = AsyncIOScheduler(timezone=tz)
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_630)), 'cron', hour=6, minute=30, day_of_week='mon,tue,wed,thu,fri')
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_12)), 'cron', hour=12, minute=0, day_of_week='mon,tue,wed,thu,fri')
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_2PM)), 'cron', hour=14, minute=0, day_of_week='mon,tue,wed,thu,fri')
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_6PM)), 'cron', hour=18, minute=0, day_of_week='mon,tue,wed,thu,fri')
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_11PM)), 'cron', hour=23, minute=0, day_of_week='mon,tue,wed,thu,fri')
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_SAT)), 'cron', hour=10, minute=0, day_of_week='sat')
    scheduler.add_job(lambda: asyncio.create_task(send_channel(app_bot, MSG_SUN_3PM)), 'cron', hour=15, minute=0, day_of_week='sun')
    scheduler.start()

def main():
    import threading
    port = int(os.environ.get("PORT", 10000))
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=port), daemon=True).start()
    app_bot = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CallbackQueryHandler(on_button))
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_msg))
    app_bot.run_polling()

if __name__ == "__main__":
    main()
