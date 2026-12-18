import os
os.environ["https_proxy"] = "http://proxy.server:3128"
os.environ["http_proxy"] = "http://proxy.server:3128"

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import datetime
from flask import Flask
import threading

TOKEN = "9095559212:AAGLvkHNaI1r5P48I7EyidtVN8edN06X_jQ"
CHANNEL_ID = "@JordanFx_551"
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
    "en": {"welcome": "Welcome To Green Pips Trading View", "acc_btn": "Account Management Service", "vip_btn": "Vip Premium Signals", "equity_ask": "Ok, How Much Is Your Account Equity?", "profit": "Ok Profit Share 50 / 50", "broker_ask": "Which Broker Are You Using?", "details": "Ok Send Me Your Account Details", "waiting": "Ok Thanks, I Am Waiting For You", "vip_info": "Most Welcome, Me And My Team Provide 3 To 5 Signals Daily - Gold, Btc, Gbp, Euro", "plan": "Select Your Plan", "payment": "Me And My Team Are Waiting For You, Please Send Payment And Must Send Screenshot", "loss": "Don't Worry, I Am Here To Help You. Your Loss Will Recover.", "other": "Ok Thanks, I Am Waiting For You", "closed": "Market Is Closed Today - Saturday / Sunday. Market Is Open Monday To Friday."},
    "ar": {"welcome": "مرحبا بك في Green Pips Trading", "acc_btn": "خدمة إدارة الحساب", "vip_btn": "إشارات VIP المميزة", "equity_ask": "حسناً، كم هو رصيد حسابك؟", "profit": "حسناً تقسيم الأرباح 50 / 50", "broker_ask": "أي وسيط تستخدم؟", "details": "حسناً، أرسل لي تفاصيل حسابك", "waiting": "حسناً شكراً، أنا في انتظارك", "vip_info": "أهلاً بك، أنا وفريقي نقدم 3 إلى 5 إشارات يومياً - ذهب، بيتكوين، جنيه، يورو", "plan": "اختر خطتك", "payment": "أنا وفريقي في انتظارك، أرسل الدفع وأرسل لقطة الشاشة", "loss": "لا تقلق، أنا هنا لمساعدتك.", "other": "حسناً شكراً، أنا في انتظارك", "closed": "السوق مغلق اليوم - السبت / الأحد. السوق مفتوح من الاثنين إلى الجمعة."},
    "fa": {"welcome": "به Green Pips Trading خوش آمدید", "acc_btn": "سرویس مدیریت حساب", "vip_btn": "سیگنال های VIP", "equity_ask": "باشه، موجودی حساب شما چقدر است؟", "profit": "باشه تقسیم سود 50 / 50", "broker_ask": "از کدام بروکر استفاده می کنید؟", "details": "باشه جزئیات حسابت را بفرست", "waiting": "باشه ممنون، منتظر شما هستم", "vip_info": "خیلی خوش آمدید، من و تیمم روزانه 3 تا 5 سیگنال می دهیم - طلا، بیت کوین، پوند، یورو", "plan": "پلن خود را انتخاب کنید", "payment": "من و تیمم منتظر شما هستیم، پرداخت را بفرست و اسکرین شات را حتما بفرست", "loss": "نگران نباش، من اینجا هستم.", "other": "باشه ممنون، منتظر شما هستم", "closed": "بازار امروز بسته است - شنبه / یکشنبه. بازار دوشنبه تا جمعه باز است."},
    "es": {"welcome": "Bienvenido a Green Pips Trading View", "acc_btn": "Servicio de Gestión de Cuenta", "vip_btn": "Señales VIP Premium", "equity_ask": "Ok, ¿Cuánto capital tienes?", "profit": "Ok Reparto de beneficios 50 / 50", "broker_ask": "¿Qué broker usas?", "details": "Ok envíame los detalles de tu cuenta", "waiting": "Ok gracias, te estoy esperando", "vip_info": "Bienvenido, yo y mi equipo damos 3 a 5 señales diarias - Oro, Btc, Gbp, Euro", "plan": "Selecciona tu plan", "payment": "Yo y mi equipo te estamos esperando, envía el pago y envía captura", "loss": "No te preocupes, estoy aquí para ayudarte.", "other": "Ok gracias, te estoy esperando", "closed": "El Mercado Está Cerrado Hoy - Sábado / Domingo. El Mercado Está Abierto De Lunes A Viernes."},
    "vi": {"welcome": "Chào Mừng Đến Green Pips Trading View", "acc_btn": "Dịch Vụ Quản Lý Tài Khoản", "vip_btn": "Tín Hiệu VIP Cao Cấp", "equity_ask": "Ok, Tài Khoản Của Bạn Có Bao Nhiêu Vốn?", "profit": "Ok Chia Lợi Nhuận 50 / 50", "broker_ask": "Bạn Đang Dùng Sàn Nào?", "details": "Ok Gửi Cho Tôi Chi Tiết Tài Khoản Của Bạn", "waiting": "Ok Cảm Ơn, Tôi Đang Đợi Bạn", "vip_info": "Chào Mừng, Tôi Và Đội Của Tôi Cung Cấp 3 Đến 5 Tín Hiệu Mỗi Ngày - Vàng, Btc, Gbp, Euro", "plan": "Chọn Gói Của Bạn", "payment": "Tôi Và Đội Của Tôi Đang Đợi Bạn, Vui Lòng Gửi Thanh Toán Và Gửi Ảnh Chụp Màn Hình", "loss": "Đừng Lo, Tôi Ở Đây Để Giúp Bạn.", "other": "Ok Cảm Ơn, Tôi Đang Đợi Bạn", "closed": "Thị Trường Đóng Cửa Hôm Nay - Thứ Bảy / Chủ Nhật. Thị Trường Mở Từ Thứ Hai Đến Thứ Sáu."},
    "id": {"welcome": "Selamat Datang Di Green Pips Trading View", "acc_btn": "Layanan Manajemen Akun", "vip_btn": "Sinyal VIP Premium", "equity_ask": "Ok, Berapa Ekuitas Di Akun Anda?", "profit": "Ok Bagi Hasil 50 / 50", "broker_ask": "Broker Apa Yang Anda Gunakan?", "details": "Ok Kirimkan Detail Akun Anda", "waiting": "Ok Terima Kasih, Saya Menunggu Anda", "vip_info": "Selamat Datang, Saya Dan Tim Saya Memberikan 3 Sampai 5 Sinyal Setiap Hari - Emas, Btc, Gbp, Euro", "plan": "Pilih Paket Anda", "payment": "Saya Dan Tim Saya Menunggu Anda, Kirim Pembayaran Dan Kirim Screenshot", "loss": "Jangan Khawatir, Saya Di Sini Untuk Membantu Anda.", "other": "Ok Terima Kasih, Saya Menunggu Anda", "closed": "Pasar Tutup Hari Ini - Sabtu / Minggu. Pasar Buka Senin Sampai Jumat."},
    "bn": {"welcome": "Green Pips Trading View এ স্বাগতম", "acc_btn": "অ্যাকাউন্ট ম্যানেজমেন্ট সার্ভিস", "vip_btn": "ভিআইপি প্রিমিয়াম সিগন্যাল", "equity_ask": "ওকে, আপনার অ্যাকাউন্টে কত ইক্যুইটি আছে?", "profit": "ওকে প্রফিট শেয়ার 50 / 50", "broker_ask": "আপনি কোন ব্রোকার ব্যবহার করেন?", "details": "ওকে আপনার অ্যাকাউন্টের ডিটেইলস পাঠান", "waiting": "ওকে ধন্যবাদ, আমি আপনার জন্য অপেক্ষা করছি", "vip_info": "স্বাগতম, আমি এবং আমার টিম প্রতিদিন 3 থেকে 5 টা সিগন্যাল দিই - গোল্ড, বিটিসি, জিবিপি, ইউরো", "plan": "আপনার প্ল্যান বেছে নিন", "payment": "আমি এবং আমার টিম আপনার জন্য অপেক্ষা করছি, পেমেন্ট পাঠান এবং স্ক্রিনশট অবশ্যই পাঠাবেন", "loss": "চিন্তা করবেন না, আমি এখানে আপনাকে সাহায্য করতে আছি।", "other": "ওকে ধন্যবাদ, আমি আপনার জন্য অপেক্ষা করছি", "closed": "আজ বাজার বন্ধ - শনিবার / রবিবার। বাজার সোমবার থেকে শুক্রবার খোলা থাকে।"},
    "fr": {"welcome": "Bienvenue Sur Green Pips Trading View", "acc_btn": "Service De Gestion De Compte", "vip_btn": "Signaux VIP Premium", "equity_ask": "Ok, Combien D'équité Avez-Vous ?", "profit": "Ok Partage De Profit 50 / 50", "broker_ask": "Quel Broker Utilisez-Vous ?", "details": "Ok Envoyez-Moi Les Détails De Votre Compte", "waiting": "Ok Merci, Je Vous Attends", "vip_info": "Bienvenue, Moi Et Mon Équipe Donnons 3 À 5 Signaux Par Jour - Or, Btc, Gbp, Euro", "plan": "Sélectionnez Votre Plan", "payment": "Moi Et Mon Équipe Vous Attendons, Envoyez Le Paiement Et La Capture", "loss": "Ne Vous Inquiétez Pas, Je Suis Là Pour Vous Aider.", "other": "Ok Merci, Je Vous Attends", "closed": "Le Marché Est Fermé Aujourd'hui - Samedi / Dimanche. Le Marché Est Ouvert Du Lundi Au Vendredi."},
    "ja": {"welcome": "Green Pips Trading View へようこそ", "acc_btn": "アカウント管理サービス", "vip_btn": "VIPプレミアムシグナル", "equity_ask": "Ok、口座の残高はいくらですか？", "profit": "Ok 利益分配 50 / 50", "broker_ask": "どのブローカーを使っていますか？", "details": "Ok 口座の詳細を送ってください", "waiting": "Ok ありがとう、待っています", "vip_info": "ようこそ、私と私のチームは毎日 3〜5 シグナルを提供します - ゴールド、BTC、GBP、ユーロ", "plan": "プランを選択してください", "payment": "私と私のチームは待っています、支払いを送ってスクリーンショットを必ず送ってください", "loss": "心配しないで、私が助けます。損失は回復します。", "other": "Ok ありがとう、待っています", "closed": "市場は今日閉まっています - 土曜 / 日曜。市場は月曜から金曜まで開いています。"},
    "ru": {"welcome": "Добро Пожаловать В Green Pips Trading View", "acc_btn": "Услуга Управления Счетом", "vip_btn": "VIP Премиум Сигналы", "equity_ask": "Ok, Сколько Эквити На Вашем Счете?", "profit": "Ok Деление Прибыли 50 / 50", "broker_ask": "Каким Брокером Вы Пользуетесь?", "details": "Ok Отправьте Мне Данные Вашего Счета", "waiting": "Ok Спасибо, Я Жду Вас", "vip_info": "Добро Пожаловать, Я И Моя Команда Даем 3 До 5 Сигналов В День - Золото, Btc, Gbp, Евро", "plan": "Выберите Ваш План", "payment": "Я И Моя Команда Ждем Вас, Отправьте Оплату И Обязательно Отправьте Скриншот", "loss": "Не Волнуйтесь, Я Здесь Чтобы Помочь Вам.", "other": "Ok Спасибо, Я Жду Вас", "closed": "Рынок Сегодня Закрыт - Суббота / Воскресенье. Рынок Открыт С Понедельника По Пятницу."},
    "tr": {"welcome": "Green Pips Trading View'a Hoş Geldiniz", "acc_btn": "Hesap Yönetim Hizmeti", "vip_btn": "Vip Premium Sinyaller", "equity_ask": "Tamam, Hesabınızda Ne Kadar Bakiye Var?", "profit": "Tamam Kar Paylaşımı 50 / 50", "broker_ask": "Hangi Brokeri Kullanıyorsunuz?", "details": "Tamam Hesap Bilgilerinizi Gönderin", "waiting": "Tamam Teşekkürler, Sizi Bekliyorum", "vip_info": "Hoş Geldiniz, Ben Ve Ekibim Günde 3 İle 5 Sinyal Veriyoruz - Altın, Btc, Gbp, Euro", "plan": "Planınızı Seçin", "payment": "Ben Ve Ekibim Sizi Bekliyoruz, Ödemeyi Gönderin Ve Mutlaka Ekran Görüntüsü Gönderin", "loss": "Merak Etmeyin, Size Yardım Etmek İçin Buradayım.", "other": "Tamam Teşekkürler, Sizi Bekliyorum", "closed": "Piyasa Bugün Kapalı - Cumartesi / Pazar. Piyasa Pazartesi'den Cuma'ya Kadar Açık."},
    "hu": {"welcome": "Üdvözöljük A Green Pips Trading View-Ban", "acc_btn": "Számlakezelési Szolgáltatás", "vip_btn": "Vip Prémium Jelek", "equity_ask": "Ok, Mennyi Tőke Van A Számláján?", "profit": "Ok Profit Megosztás 50 / 50", "broker_ask": "Melyik Brókert Használja?", "details": "Ok Küldje El A Számla Adatait", "waiting": "Ok Köszönöm, Várom Önt", "vip_info": "Üdvözöljük, Én És A Csapatom Naponta 3-5 Jelet Adunk - Arany, Btc, Gbp, Euró", "plan": "Válassza Ki A Csomagját", "payment": "Én És A Csapatom Várjuk Önt, Küldje El A Fizetést És Küldjön Képernyőképet", "loss": "Ne Aggódjon, Itt Vagyok Hogy Segítsek Önnek.", "other": "Ok Köszönöm, Várom Önt", "closed": "A Piac Ma Zárva Van - Szombat / Vasárnap. A Piac Hétfőtől Péntekig Nyitva Van."},
}

user_lang = {}
user_state = {}
def get_text(user_id, key):
    lang = user_lang.get(user_id, "en")
    return LANG.get(lang, LANG["en"]).get(key, "")
def is_weekend():
    return datetime.datetime.now().weekday() >= 5

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    try:
        if user.id != OWNER_ID:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"NEW USER CAME\nName: {user.first_name}\nUsername: @{user.username}\nID: {user.id}")
    except:
        pass
    keyboard = [[InlineKeyboardButton("English", callback_data='lang_en'), InlineKeyboardButton("Arabic", callback_data='lang_ar')], [InlineKeyboardButton("Persian", callback_data='lang_fa'), InlineKeyboardButton("Spanish", callback_data='lang_es')], [InlineKeyboardButton("Vietnamese", callback_data='lang_vi'), InlineKeyboardButton("Indonesian", callback_data='lang_id')], [InlineKeyboardButton("Bengali", callback_data='lang_bn'), InlineKeyboardButton("French", callback_data='lang_fr')], [InlineKeyboardButton("Japanese", callback_data='lang_ja'), InlineKeyboardButton("Russian", callback_data='lang_ru')], [InlineKeyboardButton("Turkish", callback_data='lang_tr'), InlineKeyboardButton("Hungarian", callback_data='lang_hu')]]
    await update.message.reply_text("Most Welcome To Green Pips Trading View 👋\n\nSelect Your Language", reply_markup=InlineKeyboardMarkup(keyboard))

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
            await context.bot.send_message(chat_id=OWNER_ID, text=f"User Selected Language: {lang}\nUser: @{q.from_user.username}")
        except:
            pass
        keyboard = [[InlineKeyboardButton(get_text(user_id, "acc_btn"), callback_data='acc')], [InlineKeyboardButton(get_text(user_id, "vip_btn"), callback_data='vip')]]
        await q.message.reply_text(get_text(user_id, "welcome"), reply_markup=InlineKeyboardMarkup(keyboard))
        return
    if data == "acc":
        user_state[user_id] = "waiting_equity"
        await q.message.reply_text(get_text(user_id, "equity_ask"))
    elif data == "vip":
        if is_weekend():
            await q.message.reply_text(get_text(user_id, "closed"))
            return
        user_state[user_id] = "none"
        await q.message.reply_text(get_text(user_id, "vip_info"))
        keyboard = [[InlineKeyboardButton("1 Month - 50$", callback_data='plan_1'), InlineKeyboardButton("6 Month - 110$", callback_data='plan_6')], [InlineKeyboardButton("1 Year - 160$", callback_data='plan_12'), InlineKeyboardButton("Lifetime - 220$", callback_data='plan_life')]]
        await q.message.reply_text(get_text(user_id, "plan"), reply_markup=InlineKeyboardMarkup(keyboard))
    elif data.startswith("plan_"):
        await q.message.reply_text(get_text(user_id, "payment"))

async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    text = update.message.text or ""
    low = text.lower()
    state = user_state.get(user_id, "none")
    if state == "waiting_equity":
        try:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"Equity Told\nUser: @{update.message.from_user.username}\nEquity: {text}")
        except:
            pass
        await update.message.reply_text(get_text(user_id, "profit"))
        user_state[user_id] = "waiting_ok"
        return
    if state == "waiting_ok":
        if "ok" in low or "yes" in low:
            await update.message.reply_text(get_text(user_id, "broker_ask"))
            user_state[user_id] = "waiting_broker"
        else:
            await update.message.reply_text(get_text(user_id, "profit"))
        return
    if state == "waiting_broker":
        user_state[user_id] = "none"
        try:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"Broker Told\nUser: @{update.message.from_user.username}\nBroker: {text}")
        except:
            pass
        await update.message.reply_text(get_text(user_id, "details"))
        await update.message.reply_text(get_text(user_id, "waiting"))
        return
    if "loss" in low or "lose" in low:
        await update.message.reply_text(get_text(user_id, "loss"))
    elif "saturday" in low or "sunday" in low or "weekend" in low or "market" in low:
        await update.message.reply_text(get_text(user_id, "closed"))
    else:
        await update.message.reply_text(get_text(user_id, "other"))

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    await update.message.reply_text(get_text(user_id, "waiting") + " - Screenshot Received")
    try:
        await context.bot.send_message(chat_id=OWNER_ID, text=f"Screenshot Sent\nUser: @{update.message.from_user.username}")
    except:
        pass

async def msg_7am(context: ContextTypes.DEFAULT_TYPE):
    try:
        if is_weekend():
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Market Is Closed Today - Saturday / Sunday ❌\nMarket Is Open Monday To Friday ✅\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
        else:
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Good Morning Guys, Are You Ready For New Signal Coming Soon Ready? 🔥\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
    except Exception as e:
        print("7am failed:", e)
async def msg_11am(context: ContextTypes.DEFAULT_TYPE):
    try:
        if is_weekend():
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Market Is Closed Today - Saturday / Sunday ❌\nMarket Is Open Monday To Friday ✅\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
        else:
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Account Management Service Available, Don't Worry No Risk No Loss 💰\nMinimum Deposit 300$ - 500$ - 1000$ - 3000$ - 5000$ - 10000$\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
    except Exception as e:
        print("11am failed:", e)
async def msg_3pm(context: ContextTypes.DEFAULT_TYPE):
    try:
        if is_weekend():
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Market Is Closed Today - Saturday / Sunday ❌\nMarket Is Open Monday To Friday ✅\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
        else:
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Big News Coming Soon 🔥 Stay Ready, Big Movement Coming. Join VIP For Fast Signals.\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
    except Exception as e:
        print("3pm failed:", e)
async def msg_last(context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.send_message(chat_id=CHANNEL_ID, text="Hello Members, I Am Here, I Want To Help You, I Need 7 Lucky Clients, Contact Fast And Recover Your Loss And Earn Good Profit 💰\nMarket Is Open Monday To Friday, Saturday / Sunday Market Is Closed.\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
    except Exception as e:
        print("last failed:", e)
async def msg_saturday_8am(context: ContextTypes.DEFAULT_TYPE):
    try:
        if datetime.datetime.now().weekday() == 5:
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Happy Weekend To My All Friends ❤️\nWherever You Are Stay Happy, Stay Blessed.\nToday Market Is Closed, We Will Meet On Monday ✅\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
    except Exception as e:
        print("sat failed:", e)
async def msg_sunday_8am(context: ContextTypes.DEFAULT_TYPE):
    try:
        if datetime.datetime.now().weekday() == 6:
            await context.bot.send_message(chat_id=CHANNEL_ID, text="Happy Sunday To My All Friends ❤️\nToday Market Is Closed, We Will Meet On Monday ✅\nContact: " + BOT_USERNAME + " / " + OWNER_USERNAME)
    except Exception as e:
        print("sun failed:", e)
async def post_init(app):
    app.job_queue.run_daily(msg_7am, time=datetime.time(hour=2, minute=0))
    app.job_queue.run_daily(msg_11am, time=datetime.time(hour=6, minute=0))
    app.job_queue.run_daily(msg_3pm, time=datetime.time(hour=10, minute=0))
    app.job_queue.run_daily(msg_last, time=datetime.time(hour=15, minute=0))
    app.job_queue.run_daily(msg_saturday_8am, time=datetime.time(hour=3, minute=0))
    app.job_queue.run_daily(msg_sunday_8am, time=datetime.time(hour=3, minute=0))
if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    app = Application.builder().token(TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    print("Bot is Live...")
    app.run_polling()
