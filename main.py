import os, asyncio
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz

BOT_TOKEN = "9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID = 8635272928
CHANNEL_ID = -1004456873702
VERSION = "V22-FINAL-TRUST-FLOW"

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot V22 Final Trust Flow"

LANGS = {"en":"English","ar":"العربية","fa":"فارسی","es":"Español","vi":"Tiếng Việt","id":"Indonesian","bn":"বাংলা","fr":"Français","ja":"日本語","ru":"Русский","tr":"Türkçe","hu":"Magyar","hi":"हिन्दी"}
KEYS = ["welcome_top","choose_service","acc_btn","vip_btn","acc_welcome","profit_msg","broker_q","login_msg","waiting","reminder","trust_guide","trust_guide2","trust_thanks","owner_btn","vip_welcome","vip_pay","vip_done","general"]

D = {}
D["en"] = "Welcome to Green Pip Select Your Language|Thank You Bro Which Service Do You Want?|Account Management|VIP Premium Signals|Welcome Bro How Much Is Your Account Balance?|Ok Perfect Profit Share 50/50 Type Ok Bro|Bro Which Broker Are You Using? Exness Or JustMarkets Or Which One?|Ok Bro Please Contact Owner To Share Your Details Safely|Ok Bro I Am Waiting For You|Bro Why Are You Silent We Are Waiting For You You Asked For Account Management And My Team Is Ready For Your Account Management Please Reply Bro|Look My Brother Don't Worry This Work Is Done Only With Trust If There Is No Trust This Work Will Not Work Please Keep Trust Me And My Team Will Give You Good Profit From Market|My Brother Me And My Team Are In Market 24 Hours And God Willing Me And My Team Will Give You Good Profit With Trust Please Keep Trust You Can Also Talk To My Owner No Problem|Thank You So Much Thank You For Trusting Me And My Team God Willing Keep Trust We Will Earn Good Profit Daily With Trust|Contact Owner|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Which Plan Do You Want?|Plan:{v} Talk To Owner For Payment Bro|Thanks Bro Contact Owner For VIP Owner: @JordanFx_551|Type /start"
D["ar"] = "Welcome to Green Pip Select Your Language|شكرا أخي أي خدمة تريد؟|إدارة الحساب|إشارات VIP المميزة|أهلا أخي كم رصيد حسابك؟|حسنا ممتاز تقسيم الأرباح 50/50 اكتب حسنا أخي|أخي أي وسيط تستخدم؟ Exness أم JustMarkets أم أي واحد؟|حسنا أخي تواصل مع المالك لمشاركة التفاصيل بأمان|أنا أنتظرك أخي|أخي لماذا أنت صامت نحن ننتظرك طلبت إدارة الحساب وفريقي جاهز لإدارة الحساب من فضلك رد أخي|انظر أخي لا تقلق هذا العمل يتم فقط بالثقة إذا لم تكن هناك ثقة لن يعمل هذا العمل من فضلك ثق بي أنا وفريقي سنعطيك ربحا جيدا من السوق|أخي أنا وفريقي في السوق 24 ساعة وبإذن الله أنا وفريقي سنعطيك ربحا جيدا بالثقة ثق بي يمكنك أيضا التحدث مع مالكي لا مشكلة|شكرا جزيلا شكرا لثقتك بي وبفريقي وبإذن الله حافظ على الثقة سنربح ربحا جيدا يوميا بالثقة|تواصل مع المالك|إشارات VIP المميزة يوميا 3-5 إشارات شهر واحد $50 6 أشهر $110 سنة واحدة $170 مدى الحياة $230 أي خطة تريد؟|الخطة:{v} تحدث مع المالك للدفع أخي|شكرا أخي تواصل مع المالك لـ VIP Owner: @JordanFx_551|اكتب /start"
D["fa"] = "Welcome to Green Pip Select Your Language|ممنون برادر کدام سرویس را می خواهی؟|مدیریت حساب|سیگنال های ویژه VIP|خوش آمدی برادر موجودی حسابت چقدر است؟|باشه عالی تقسیم سود 50/50 بنویس باشه برادر|برادر از کدام بروکر استفاده می کنی؟ Exness یا JustMarkets یا کدام؟|باشه برادر لطفا با مالک تماس بگیر تا جزئیات را امن بفرستی|منتظرت هستم برادر|برادر چرا ساکتی ما منتظر تو هستیم تو مدیریت حساب خواستی و تیمم برای مدیریت حساب آماده است لطفا جواب بده برادر|نگاه کن برادرم نگران نباش این کار فقط با اعتماد انجام می شود اگر اعتماد نباشد این کار انجام نمی شود لطفا اعتماد کن من و تیمم از بازار سود خوبی به تو می دهیم|برادرم من و تیمم 24 ساعت در بازار هستیم و به خواست خدا من و تیمم با اعتماد سود خوبی به تو می دهیم اعتماد کن می توانی با مالکم هم حرف بزنی مشکلی نیست|خیلی ممنون ممنون بابت اعتمادت به من و تیمم به خواست خدا اعتماد را حفظ کن روزانه با اعتماد سود خوبی می بریم|تماس با مالک|سیگنال های ویژه VIP روزانه 3-5 سیگنال 1 ماه $50 6 ماه $110 1 سال $170 مادام العمر $230 کدام پلن را می خواهی؟|پلن:{v} برای پرداخت با مالک حرف بزن برادر|ممنون برادر برای VIP با مالک تماس بگیر Owner: @JordanFx_551|بنویس /start"
D["tr"] = "Welcome to Green Pip Select Your Language|Teşekkürler Bro Hangi hizmeti istiyorsun?|Hesap Yönetimi|VIP Premium Sinyaller|Hoş geldin Bro Hesabının balance ne kadar?|Tamam Mükemmel Kar paylaşımı 50/50 Yaz Ok Bro|Bro Hangi broker kullanıyorsun? Exness mi JustMarkets mi hangisi?|Tamam Bro Detayları Güvenli Paylaşmak İçin Owner İle İletişime Geç|Tamam Bro Seni bekliyorum Bro|Bro Neden Sessizsin Seni Bekliyoruz Hesap Yönetimi İstedin Ve Ekibim Hesap Yönetimi İçin Hazır Lütfen Cevap Ver Bro|Bak Kardeşim Merak Etme Bu İş Sadece Güvenle Yapılır Güven Olmazsa Bu İş Olmaz Lütfen Güven Ben Ve Ekibim Sana Piyasadan Güzel Kar Vereceğiz|Kardeşim Ben Ve Ekibim Piyasada 24 Saatiz Ve İnşallah Ben Ve Ekibim Güvenle Sana Güzel Kar Vereceğiz Güvenini Koru Owner İle De Konuşabilirsin Sorun Yok|Çok Teşekkürler Bana Ve Ekibime Güvendiğin İçin Teşekkürler İnşallah Güveni Koru Güvenle Her Gün Güzel Kar Kazanacağız|Owner İle İletişime Geç|VIP Premium Sinyaller Günlük 3-5 Sinyal 1 Ay $50 6 Ay $110 1 Yıl $170 Ömür Boyu $230 Hangi Planı İstiyorsun?|Plan:{v} Ödeme İçin Owner İle Konuş Bro|Teşekkürler Bro VIP İçin Owner İle İletişime Geç Owner: @JordanFx_551|Yaz /start"

# Baqi languages ke liye English fallback - is se kabhi IndexError nahi aayega
for _lc in LANGS:
    if _lc not in D:
        D[_lc] = D["en"]

def T(lang, key):
    parts = D.get(lang, D["en"]).split("|")
    # Safety: agar koi part kam ho to khali na de, English se le lo
    if len(parts) < len(KEYS):
        parts = parts + D["en"].split("|")[len(parts):]
    try:
        idx = KEYS.index(key)
        return parts[idx]
    except:
        return parts[0]

def lang_keyboard():
    btns = []
    row = []
    for code, name in LANGS.items():
        row.append(InlineKeyboardButton(name, callback_data=f"lang_{code}"))
        if len(row) == 2:
            btns.append(row)
            row = []
    if row:
        btns.append(row)
    return InlineKeyboardMarkup(btns)

def service_keyboard(lang):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(T(lang, "acc_btn"), callback_data="svc_acc")],
        [InlineKeyboardButton(T(lang, "vip_btn"), callback_data="svc_vip")]
    ])

def owner_keyboard(lang):
    return InlineKeyboardMarkup([[InlineKeyboardButton(T(lang, "owner_btn"), url="https://t.me/JordanFx_551")]])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    context.user_data["step"] = "lang"
    await update.message.reply_text(T("en", "welcome_top"), reply_markup=lang_keyboard())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    lang = context.user_data.get("lang", "en")

    if data.startswith("lang_"):
        lang = data.split("_")[1]
        context.user_data["lang"] = lang
        context.user_data["step"] = "service"
        await q.edit_message_text(T(lang, "choose_service"), reply_markup=service_keyboard(lang))
        return

    if data == "svc_acc":
        context.user_data["step"] = "balance"
        await q.edit_message_text(T(lang, "acc_welcome"))
        return

    if data == "svc_vip":
        context.user_data["step"] = "vip"
        await q.edit_message_text(T(lang, "vip_welcome"))
        return

    if data.startswith("vip_"):
        plan = data.replace("vip_", "")
        await q.edit_message_text(T(lang, "vip_pay").format(v=plan), reply_markup=owner_keyboard(lang))
        return

async def on_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "en")
    step = context.user_data.get("step", "")
    text = (update.message.text or "").strip().lower()

    if text == "/start":
        await start(update, context)
        return

    # Trust flow
    if "trust" in text or "how can i trust" in text or "güven" in text:
        await update.message.reply_text(T(lang, "trust_guide"))
        await update.message.reply_text(T(lang, "trust_guide2"), reply_markup=owner_keyboard(lang))
        context.user_data["step"] = "trust_done"
        return

    if step == "balance":
        context.user_data["step"] = "profit"
        await update.message.reply_text(T(lang, "profit_msg"))
        return

    if step == "profit":
        if "ok" in text:
            context.user_data["step"] = "broker"
            await update.message.reply_text(T(lang, "broker_q"))
        else:
            await update.message.reply_text(T(lang, "profit_msg"))
        return

    if step == "broker":
        context.user_data["step"] = "waiting"
        await update.message.reply_text(T(lang, "login_msg"), reply_markup=owner_keyboard(lang))
        await update.message.reply_text(T(lang, "waiting"))
        # 1 ghante baad reminder ke liye job
        try:
            context.job_queue.run_once(send_reminder, 3600, chat_id=update.effective_chat.id, data={"lang": lang}, name=f"rem_{update.effective_chat.id}")
        except:
            pass
        return

    if step == "vip":
        await update.message.reply_text(T(lang, "vip_welcome"))
        return

    if step == "trust_done":
        await update.message.reply_text(T(lang, "trust_thanks"), reply_markup=owner_keyboard(lang))
        return

    # Default
    if step in ["waiting", ""]:
        await update.message.reply_text(T(lang, "general"))
        return

async def send_reminder(context: ContextTypes.DEFAULT_TYPE):
    lang = context.job.data.get("lang", "en")
    await context.bot.send_message(chat_id=context.job.chat_id, text=T(lang, "reminder"))

async def main():
    token = BOT_TOKEN or os.environ.get("BOT_TOKEN", "")
    if not token:
        print("BOT_TOKEN missing! Render Env me BOT_TOKEN dalo")
        return
    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(on_button))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_msg))
    # VIP plan buttons ke liye alag handler nahi chahiye, on_button hi kaafi hai
    print(f"Bot {VERSION} Started")
    await application.initialize()
    await application.start()
    await application.updater.start_polling()
    # Flask + Bot ek saath
    import threading
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000))), daemon=True).start()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
