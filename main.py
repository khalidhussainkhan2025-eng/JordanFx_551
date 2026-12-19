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
 "welcome_lang": "Welcome To Green Pips Trading View ✨\n\nBro, Select Your Language 🌍",
 "choose_service": "Thank You For Choosing Me Bro 🙏\n\nWhich service do you want?",
 "acc_btn": "Account Management 💼",
 "vip_btn": "VIP Premium Signals 👑",
 "acc_welcome": "Welcome Bro ✨\n\nHow Much Is Your Account Equity Bro? 💰",
 "broker_q": "Okay Bro 👍\nYour Equity: {v}\n\nProfit Share Will Be 50 / 50 🤝\n\nWhich Broker Do You Use Bro? 📊\nExample: Exness, JustMarkets, FBS, XM, OctaFX",
 "details_q": "Okay Bro 👍\nThanks For Trusting Me ❤️\nYour Broker: {v}\n\nSend Me Your Account Details 📩\nLogin / Password / Server Name",
 "waiting": "Okay Bro, I Am Waiting For You... ⏳\n\nYou Can Ask Me - How Can I Trust You?",
 "reminder": "Bro, You Selected Account Management 💼\nWhy Are You Silent? 🤔\n\nMarket Is Running Very Well Right Now 📈🔥 Come And Work With Our Team, InshaAllah You Will Get Very Good Profit With Trust ❤️🤝\n\nSend Me Your Details Bro, I Am Waiting For You... ⏳",
 "trust": "Bro, Believe Me 🤝 Me And My Team Do Professional Work And Earn Good Profit 💰\n\nIf You Want To Talk More, You Can Talk To My Owner And My Team.\n\nBelieve Me Bro, Me And My Team Give Good Profit To People In Our Channel. If You Don't Believe, Join Our Channel And Check Our Signals And Performance Work 📈\n\nPlease Type - I Trust You",
 "acc_done": "Thank You For Trusting Me And My Team ❤️ We Are Grateful To You From Our Heart.\n\nNow You Can Talk To My Owner For More Discussion.\n\nOwner: @JordanFx_551",
 "owner_btn": "Contact Owner 📞",
 "vip_welcome": "Welcome To Green Pips Trading View VIP 👑✨\n\nMe And My Team Give Daily 3 To 5 Signals In Our VIP Channel. People Earn Good Profit 💰\n\nSignals: Gold 🥇, BTC ₿, EUR 💶, GBP 💷 Available 24 Hours ⏰\n\nIf You Want To Join VIP:\n1 Month - $50\n6 Months - $110\n1 Year - $170\nLifetime - $230\n\nTell Me Which One Do You Choose Bro?",
 "vip_pay": "Okay Bro 👍\nYour Plan: {v}\n\nThank You ❤️\nNow You Can Talk To My Team And My Owner.\nIf You Want To Send Screenshot, Send It To My Owner 📸",
 "vip_done": "Thank You For Trusting Me And My Team ❤️\n\nNow Please Contact My Owner. Send Your Screenshot To My Owner 📸\n\nOwner: @JordanFx_551",
 "general": "Please type /start to start again."
},
"ar": {
 "welcome_lang": "Welcome To Green Pips Trading View ✨\n\nBro, Select Your Language 🌍",
 "choose_service": "شكراً لاختيارك لي Bro 🙏\nأي خدمة تريد؟",
 "acc_btn": "إدارة الحساب 💼",
 "vip_btn": "إشارات VIP 👑",
 "acc_welcome": "Welcome Bro ✨\nكم هو رأس مال حسابك Bro؟ 💰",
 "broker_q": "Okay Bro 👍\nرأس مالك: {v}\nتقسيم الأرباح 50 / 50 🤝\n\nأي وسيط تستخدم Bro؟ 📊",
 "details_q": "Okay Bro 👍\nشكراً لثقتك بي ❤️\nوسيطك: {v}\n\nأرسل تفاصيل حسابك 📩",
 "waiting": "Okay Bro, أنا في انتظارك... ⏳",
 "reminder": "Bro, لقد اخترت إدارة الحساب 💼\nلماذا أنت صامت؟ 🤔\nالسوق يعمل بشكل جيد جداً الآن 📈🔥 تعال واعمل مع فريقنا، إن شاء الله ستحصل على ربح جيد جداً مع الثقة ❤️🤝",
 "trust": "Bro, صدقني 🤝 أنا وفريقي نعمل باحترافية ونحقق ربحاً جيداً 💰\nانضم إلى قناتنا وتحقق من إشاراتنا وأدائنا 📈",
 "acc_done": "شكراً لثقتك بي وبفريقي ❤️\nالآن يمكنك التحدث مع مالكي.\nالمالك: @JordanFx_551",
 "owner_btn": "اتصل بالمالك 📞",
 "vip_welcome": "Welcome To VIP 👑✨\nأنا وفريقي نعطي يومياً 3 إلى 5 إشارات 💰\nذهب 🥇، BTC ₿، EUR 💶، GBP 💷 24 ساعة.\n1 شهر - $50\n6 أشهر - $110\n1 سنة - $170\nمدى الحياة - $230",
 "vip_pay": "Okay Bro 👍\nخطتك: {v}\nشكراً لك ❤️\nالآن تحدث مع فريقي ومالكي. أرسل لقطة الشاشة لمالكي 📸",
 "vip_done": "شكراً لثقتك بي وبفريقي ❤️\nاتصل بمالكي الآن. أرسل لقطة الشاشة لمالكي 📸\nالمالك: @JordanFx_551",
 "general": "اكتب /start للبدء من جديد."
},
"fa": {
 "welcome_lang": "Welcome To Green Pips Trading View ✨\n\nBro, Select Your Language 🌍",
 "choose_service": "ممنون که من را انتخاب کردی Bro 🙏\nکدام سرویس را می‌خواهی؟",
 "acc_btn": "مدیریت حساب 💼",
 "vip_btn": "سیگنال VIP 👑",
 "acc_welcome": "Welcome Bro ✨\nموجودی حساب شما چقدر است Bro؟ 💰",
 "broker_q": "Okay Bro 👍\nموجودی شما: {v}\nتقسیم سود 50 / 50 🤝\n\nاز کدام بروکر استفاده می‌کنی Bro؟ 📊",
 "details_q": "Okay Bro 👍\nممنون از اعتمادت ❤️\nبروکر شما: {v}\n\nجزئیات حسابت را بفرست 📩",
 "waiting": "Okay Bro, منتظر شما هستم... ⏳",
 "reminder": "Bro, شما مدیریت حساب را انتخاب کردی 💼\nچرا ساکت شدی؟ 🤔\nبازار الان خیلی خوب است 📈🔥 بیا با تیم ما کار کن، انشاءالله سود خیلی خوبی با اعتماد می‌گیری ❤️🤝",
 "trust": "Bro, به من اعتماد کن 🤝 من و تیمم کار حرفه‌ای می‌کنیم و سود خوب می‌گیریم 💰\nبه کانال ما بپیوند و سیگنال‌ها و عملکرد ما را چک کن 📈",
 "acc_done": "ممنون از اعتمادت به من و تیمم ❤️\nحالا می‌توانی با مالکم صحبت کنی.\nمالک: @JordanFx_551",
 "owner_btn": "تماس با مالک 📞",
 "vip_welcome": "به VIP خوش آمدید 👑✨\nمن و تیمم روزانه 3 تا 5 سیگنال می‌دهیم 💰\nطلا 🥇، BTC ₿، EUR 💶، GBP 💷 24 ساعته.\n1 ماه - $50\n6 ماه - $110\n1 سال - $170\nمادام العمر - $230",
 "vip_pay": "Okay Bro 👍\nپلن شما: {v}\nممنون ❤️\nحالا با تیم و مالکم صحبت کن. اسکرین شات را به مالکم بفرست 📸",
 "vip_done": "ممنون از اعتمادت ❤️\nحالا با مالکم تماس بگیر. اسکرین شات را به مالکم بفرست 📸\nمالک: @JordanFx_551",
 "general": "برای شروع دوباره /start بنویس."
},
"hi": {
 "welcome_lang": "Welcome To Green Pips Trading View ✨\n\nBro, Select Your Language 🌍",
 "choose_service": "Mujhe Chunne Ke Liye Dhanyawad Bro 🙏\nKaun Si Service Chahiye?",
 "acc_btn": "Account Management 💼",
 "vip_btn": "VIP Premium Signals 👑",
 "acc_welcome": "Welcome Bro ✨\nAapke Account Ki Equity Kitni Hai Bro? 💰",
 "broker_q": "Okay Bro 👍\nAapki Equity: {v}\nProfit Share 50 / 50 Hoga 🤝\n\nAap Kaun Sa Broker Use Karte Ho Bro? 📊",
 "details_q": "Okay Bro 👍\nTrust Karne Ke Liye Thanks ❤️\nAapka Broker: {v}\n\nApni Account Details Bhej Dijiye 📩",
 "waiting": "Okay Bro, Main Aapka Wait Kar Raha Hoon... ⏳",
 "reminder": "Bro, Aapne Account Management Select Kiya Tha 💼\nAap Kyun Khamosh Ho Gaye Ho? 🤔\nMarket Abhi Bahut Achhi Chal Rahi Hai 📈🔥 Aayen Hamari Team Ke Saath Kaam Karen, InshaAllah Aapko Achha Khasa Munafa Milega Bharose Ke Saath ❤️🤝",
 "trust": "Bro, Bharosa Rakhiye 🤝 Main Aur Meri Team Professional Kaam Karte Hain Aur Achha Profit Kamate Hain 💰\nHamare Channel Mein Join Karke Hamare Signals Aur Performance Check Kijiye 📈",
 "acc_done": "Mujh Par Aur Meri Team Par Bharosa Karne Ke Liye Dhanyawad ❤️\nAb Aap Mere Owner Se Baat Kar Sakte Hain.\nOwner: @JordanFx_551",
 "owner_btn": "Contact Owner 📞",
 "vip_welcome": "VIP Mein Welcome 👑✨\nMain Aur Meri Team Roz 3 Se 5 Signals Dete Hain 💰\nGold 🥇, BTC ₿, EUR 💶, GBP 💷 24 Ghante.\n1 Mahina - $50\n6 Mahina - $110\n1 Saal - $170\nLifetime - $230",
 "vip_pay": "Okay Bro 👍\nAapka Plan: {v}\nDhanyawad ❤️\nAb Meri Team Aur Owner Se Baat Kar Sakte Hain. Screenshot Owner Ko Bhej Dijiye 📸",
 "vip_done": "Bharosa Karne Ke Liye Dhanyawad ❤️\nAb Owner Se Contact Kijiye. Screenshot Owner Ko Bhejiye 📸\nOwner: @JordanFx_551",
 "general": "Dobara shuru karne ke liye /start likhiye."
},
"bn": {
 "welcome_lang": "Welcome To Green Pips Trading View ✨\n\nBro, Select Your Language 🌍",
 "choose_service": "আমাকে বেছে নেওয়ার জন্য ধন্যবাদ Bro 🙏\nকোন সার্ভিস চান?",
 "acc_btn": "Account Management 💼",
 "vip_btn": "VIP Premium Signals 👑",
 "acc_welcome": "Welcome Bro ✨\nআপনার Account Equity কত Bro? 💰",
 "broker_q": "Okay Bro 👍\nআপনার Equity: {v}\nProfit Share 50 / 50 হবে 🤝\n\nআপনি কোন Broker ব্যবহার করেন Bro? 📊",
 "details_q": "Okay Bro 👍\nবিশ্বাস করার জন্য ধন্যবাদ ❤️\nআপনার Broker: {v}\n\nআপনার Account Details পাঠান 📩",
 "waiting": "Okay Bro, আমি আপনার জন্য অপেক্ষা করছি... ⏳",
 "reminder": "Bro, আপনি Account Management Select করেছিলেন 💼\nআপনি কেন চুপ হয়ে গেলেন? 🤔\nMarket এখন খুব ভালো চলছে 📈🔥 আসুন আমাদের টিমের সাথে কাজ করুন, ইনশাআল্লাহ আপনি বিশ্বাসের সাথে খুব ভালো লাভ পাবেন ❤️🤝",
 "trust": "Bro, বিশ্বাস রাখুন 🤝 আমি এবং আমার টিম পেশাদার কাজ করি এবং ভালো লাভ করি 💰\nআমাদের চ্যানেলে যোগ দিন এবং আমাদের Signals ও Performance দেখুন 📈",
 "acc_done": "আমাকে এবং আমার টিমকে বিশ্বাস করার জন্য ধন্যবাদ ❤️\nএখন আপনি আমার Owner এর সাথে কথা বলতে পারেন।\nOwner: @JordanFx_551",
 "owner_btn": "Contact Owner 📞",
 "vip_welcome": "VIP-তে স্বাগতম 👑✨\nআমি এবং আমার টিম প্রতিদিন 3 থেকে 5টি Signal দিই 💰\nGold 🥇, BTC ₿, EUR 💶, GBP 💷 24 ঘন্টা।\n1 মাস - $50\n6 মাস - $110\n1 বছর - $170\nLifetime - $230",
 "vip_pay": "Okay Bro 👍\nআপনার Plan: {v}\nধন্যবাদ ❤️\nএখন আপনি আমার টিম এবং Owner এর সাথে কথা বলতে পারেন। Screenshot Owner কে পাঠান 📸",
 "vip_done": "বিশ্বাস করার জন্য ধন্যবাদ ❤️\nএখন Owner এর সাথে যোগাযোগ করুন। Screenshot Owner কে পাঠান 📸\nOwner: @JordanFx_551",
 "general": "আবার শুরু করতে /start লিখুন।"
}
}
for _k in ["es", "vi", "id", "fr", "ja", "ru", "tr", "hu"]:
    T[_k] = T["en"]

MSG_630 = "☀️ Good Morning All My Friends ☀️ 🌅🙏\n\nAre You Ready? 💪🔥\nNew Signal Coming Soon... Stay Ready 🚀📈\n\nGreen Pips Trading View ✨"
MSG_12 = "💼 Account Management Service Available ✅💰📈\n\nIf Any Bro's Account Is Running In Loss, Contact Our Team. We Will Recover Your Loss. 🤝💪\n\nMinimum Deposit:\n💵 $300 | $500 | $1000 | $2000 | $3000 | $5000 | $10000 | $50000\n\nProfit Share 50 / 50 🤝\nContact Owner: @JordanFx_551 📞"
MSG_2PM = "⚠️ Attention Traders ⚠️🚨\n\nSome Big News Is Coming. Be Careful. 👀📉📈\n\nIf Your Account Is Stuck Or You Want To Manage Your Account, Contact Us. 🤝\n\n🍀 7 Lucky Clients Write HELP In Message. 🍀🎁 Our Team Will Help You. 🙏\n\nContact Owner: @JordanFx_551 📞"
MSG_6PM = "📈 Market Is Running Very Well Today 📈🔥💰\n\nIf Any Bro's Account Is Stuck, Contact Us Quickly. We Will Help You. 🤝\n\nGreen Pips Trading View ✨\nOwner: @JordanFx_551"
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

def lang_keyboard():
    lang_list = list(LANGS.items())
    kb = []
    for i in range(0, len(lang_list), 2):
        row = [InlineKeyboardButton(lang_list[i][1], callback_data=f"lang_{lang_list[i][0]}")]
        if i + 1 < len(lang_list):
            row.append(InlineKeyboardButton(lang_list[i+1][1], callback_data=f"lang_{lang_list[i+1][0]}"))
        kb.append(row)
    return InlineKeyboardMarkup(kb)

async def send_reminder_after_1h(bot, chat_id, lang):
    await asyncio.sleep(3600)
    try:
        await bot.send_message(chat_id=chat_id, text=txt(lang, "reminder"))
    except Exception as e:
        print(f"Reminder failed: {e}")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    context.user_data["step"] = "wait_lang"
    await update.message.reply_text(txt("en", "welcome_lang"), reply_markup=lang_keyboard())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    lang = context.user_data.get("lang", "en")
    if data.startswith("lang_"):
        lang = data.split("_")[1]
        if lang not in T: lang = "en"
        context.user_data["lang"] = lang
        kb = [
            [InlineKeyboardButton(txt(lang, "acc_btn"), callback_data="svc_acc")],
            [InlineKeyboardButton(txt(lang, "vip_btn"), callback_data="svc_vip")]
        ]
        await q.message.reply_text(txt(lang, "choose_service"), reply_markup=InlineKeyboardMarkup(kb))
    elif data == "svc_acc":
        context.user_data["step"] = "equity"
        await q.message.reply_text(txt(lang, "acc_welcome"))
    elif data == "svc_vip":
        context.user_data["step"] = "vip"
        await q.message.reply_text(txt(lang, "vip_welcome"))

async def on_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "en")
    step = context.user_data.get("step")
    text = (update.message.text or "").strip()
    if not step:
        return
    if step == "equity":
        context.user_data["equity"] = text
        context.user_data["step"] = "broker_wait"
        await update.message.reply_text(txt(lang, "broker_q").format(v=text))
        return
    if step == "broker_wait":
        context.user_data["broker"] = text
        context.user_data["step"] = "details"
        await update.message.reply_text(txt(lang, "details_q").format(v=text))
        chat_id = update.message.chat_id
        user_lang = lang
        asyncio.create_task(send_reminder_after_1h(context.bot, chat_id, user_lang))
        return
    if step == "details":
        context.user_data["step"] = "wait_trust"
        await update.message.reply_text(txt(lang, "waiting"))
        return
    if step == "wait_trust":
        context.user_data["step"] = "trust_yes"
        await update.message.reply_text(txt(lang, "trust"))
        return
    if step == "trust_yes":
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await update.message.reply_text(txt(lang, "acc_done"), reply_markup=InlineKeyboardMarkup(kb))
        try:
            await context.bot.send_message(OWNER_ID, f"New Account Management Client - TRUSTED\nUser: @{update.message.from_user.username}\nEquity: {context.user_data.get('equity')}\nBroker: {context.user_data.get('broker')}\nLang: {lang}")
        except Exception: pass
        context.user_data["step"] = "done"
        return
    if step == "vip":
        context.user_data["plan"] = text
        context.user_data["step"] = "vip_done"
        await update.message.reply_text(txt(lang, "vip_pay").format(v=text))
        return
    if step == "vip_done":
        kb = [[InlineKeyboardButton(txt(lang, "owner_btn"), url="https://t.me/JordanFx_551")]]
        await update.message.reply_text(txt(lang, "vip_done"), reply_markup=InlineKeyboardMarkup(kb))
        try:
            await context.bot.send_message(OWNER_ID, f"New VIP Client\nUser: @{update.message.from_user.username}\nPlan: {context.user_data.get('plan')}\nLang: {lang}")
        except Exception: pass
        context.user_data["step"] = "done"
        return
    return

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
