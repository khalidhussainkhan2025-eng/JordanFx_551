import os,asyncio
from flask import Flask
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,ContextTypes,MessageHandler,filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz
BOT_TOKEN="9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID=8635272928
CHANNEL_ID=-1004456873702
VERSION="V22-FINAL-TRUST-FLOW"
app=Flask(__name__)
@app.route('/')
def home():
    return "Bot V22 Final Trust Flow"
LANGS={"en":"English","ar":"العربية","fa":"فارسی","es":"Español","vi":"Tiếng Việt","id":"Indonesian","bn":"বাংলা","fr":"Français","ja":"日本語","ru":"Русский","tr":"Türkçe","hu":"Magyar","hi":"हिन्दी"}
KEYS=["welcome_top","choose_service","acc_btn","vip_btn","acc_welcome","profit_msg","broker_q","login_msg","waiting","reminder","trust_guide","trust_guide2","trust_thanks","owner_btn","vip_welcome","vip_pay","vip_done","general"]
D={}
D["en"]="Welcome to Green Pip Select Your Language|Thank You Bro Which Service Do You Want?|Account Management|VIP Premium Signals|Welcome Bro How Much Is Your Account Balance?|Ok Perfect Profit Share 50/50 Type Ok Bro|Bro Which Broker Are You Using? Exness Or JustMarkets Or Which One?|Ok Bro Please Contact Owner To Share Your Details Safely|Ok Bro I Am Waiting For You|Bro Why Are You Silent We Are Waiting For You You Asked For Account Management And My Team Is Ready For Your Account Management Please Reply Bro|Look My Brother Don't Worry This Work Is Done Only With Trust If There Is No Trust This Work Will Not Work Please Keep Trust Me And My Team Will Give You Good Profit From Market|My Brother Me And My Team Are In Market 24 Hours And God Willing Me And My Team Will Give You Good Profit With Trust Please Keep Trust You Can Also Talk To My Owner No Problem|Thank You So Much Thank You For Trusting Me And My Team God Willing Keep Trust We Will Earn Good Profit Daily With Trust|Contact Owner|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Which Plan Do You Want?|Plan:{v} Talk To Owner For Payment Bro|Thanks Bro Contact Owner For VIP Owner: @JordanFx_551|Type /start"
D["ar"]="Welcome to Green Pip Select Your Language|شكرا أخي أي خدمة تريد؟|إدارة الحساب|إشارات VIP المميزة|أهلا أخي كم رصيد حسابك؟|حسنا ممتاز تقسيم الأرباح 50/50 اكتب حسنا أخي|أخي أي وسيط تستخدم؟ Exness أم JustMarkets أم أي واحد؟|حسنا أخي تواصل مع المالك لمشاركة التفاصيل بأمان|أنا أنتظرك أخي|أخي لماذا أنت صامت نحن ننتظرك طلبت إدارة الحساب وفريقي جاهز لإدارة الحساب من فضلك رد أخي|انظر أخي لا تقلق هذا العمل يتم فقط بالثقة إذا لم تكن هناك ثقة لن يعمل هذا العمل من فضلك ثق بي أنا وفريقي سنعطيك ربحا جيدا من السوق|أخي أنا وفريقي في السوق 24 ساعة وبإذن الله أنا وفريقي سنعطيك ربحا جيدا بالثقة ثق بي يمكنك أيضا التحدث مع مالكي لا مشكلة|شكرا جزيلا شكرا لثقتك بي وبفريقي وبإذن الله حافظ على الثقة سنربح ربحا جيدا يوميا بالثقة|تواصل مع المالك|إشارات VIP المميزة يوميا 3-5 إشارات شهر واحد $50 6 أشهر $110 سنة واحدة $170 مدى الحياة $230 أي خطة تريد؟|الخطة:{v} تحدث مع المالك للدفع أخي|شكرا أخي تواصل مع المالك لـ VIP Owner: @JordanFx_551|اكتب /start"
D["fa"]="Welcome to Green Pip Select Your Language|ممنون برادر کدام سرویس را می خواهی؟|مدیریت حساب|سیگنال های ویژه VIP|خوش آمدی برادر موجودی حسابت چقدر است؟|باشه عالی تقسیم سود 50/50 بنویس باشه برادر|برادر از کدام بروکر استفاده می کنی؟ Exness یا JustMarkets یا کدام؟|باشه برادر لطفا با مالک تماس بگیر تا جزئیات را امن بفرستی|منتظرت هستم برادر|برادر چرا ساکتی ما منتظر تو هستیم تو مدیریت حساب خواستی و تیمم برای مدیریت حساب آماده است لطفا جواب بده برادر|نگاه کن برادرم نگران نباش این کار فقط با اعتماد انجام می شود اگر اعتماد نباشد این کار انجام نمی شود لطفا اعتماد کن من و تیمم از بازار سود خوبی به تو می دهیم|برادرم من و تیمم 24 ساعت در بازار هستیم و به خواست خدا من و تیمم با اعتماد سود خوبی به تو می دهیم اعتماد کن می توانی با مالکم هم حرف بزنی مشکلی نیست|خیلی ممنون ممنون بابت اعتمادت به من و تیمم به خواست خدا اعتماد را حفظ کن روزانه با اعتماد سود خوبی می بریم|تماس با مالک|سیگنال های ویژه VIP روزانه 3-5 سیگنال 1 ماه $50 6 ماه $110 1 سال $170 مادام العمر $230 کدام پلن را می خواهی؟|پلن:{v} برای پرداخت با مالک حرف بزن برادر|ممنون برادر برای VIP با مالک تماس بگیر Owner: @JordanFx_551|بنویس /start"
D["es"]="Welcome to Green Pip Select Your Language|Gracias Bro ¿Qué servicio quieres?|Gestión de Cuenta|Señales VIP Premium|Bienvenido Bro ¿Cuánto es tu balance?|Ok Perfecto Reparto de ganancias 50/50 Escribe Ok Bro|Bro ¿Qué broker estás usando? ¿Exness o JustMarkets o cuál?|Ok Bro Por Favor Contacta Al Owner Para Compartir Tus Detalles De Forma Segura|Te estoy esperando Bro|Bro ¿Por qué estás en silencio? Te estamos esperando Pediste gestión de cuenta y mi equipo está listo para la gestión de cuenta Por favor responde Bro|Mira Hermano No Te Preocupes Este Trabajo Solo Se Hace Con Confianza Si No Hay Confianza Este Trabajo No Funcionará Por Favor Ten Confianza Yo Y Mi Equipo Te Daremos Buena Ganancia Del Mercado|Hermano Yo Y Mi Equipo Estamos En El Mercado 24 Horas Y Si Dios Quiere Yo Y Mi Equipo Te Daremos Buena Ganancia Con Confianza Ten Confianza También Puedes Hablar Con Mi Owner Sin Problema|Muchas Gracias Gracias Por Confiar En Mí Y En Mi Equipo Si Dios Quiere Mantén La Confianza Ganaremos Buena Ganancia Diaria Con Confianza|Contactar Owner|Señales VIP Premium Diario 3-5 señales 1 mes $50 6 meses $110 1 año $170 De por vida $230 ¿Qué plan quieres?|Plan:{v} Habla con el owner para el pago Bro|Gracias Bro Contacta al owner para VIP Owner: @JordanFx_551|Escribe /start"
D["vi"]="Welcome to Green Pip Select Your Language|Cảm ơn Bro Bạn muốn dịch vụ nào?|Quản Lý Tài Khoản|Tín Hiệu VIP Premium|Chào mừng Bro Số dư tài khoản của bạn bao nhiêu?|Ok Tuyệt vời Chia lợi nhuận 50/50 Gõ Ok Bro|Bro Bạn đang dùng broker nào? Exness hay JustMarkets hay cái nào?|Ok Bro Vui Lòng Liên Hệ Owner Để Chia Sẻ Thông Tin An Toàn|Tôi đang đợi bạn Bro|Bro Sao Bạn Im Lặng Chúng Tôi Đang Đợi Bạn Bạn Đã Yêu Cầu Quản Lý Tài Khoản Và Đội Của Tôi Đã Sẵn Sàng Cho Quản Lý Tài Khoản Vui Lòng Trả Lời Bro|Nhìn Này Anh Đừng Lo Công Việc Này Chỉ Làm Được Bằng Niềm Tin Nếu Không Có Niềm Tin Công Việc Này Sẽ Không Chạy Vui Lòng Tin Tưởng Tôi Và Đội Của Tôi Sẽ Cho Bạn Lợi Nhuận Tốt Từ Thị Trường|Anh Tôi Và Đội Của Tôi Ở Trong Thị Trường 24 Giờ Và Nếu Chúa Muốn Tôi Và Đội Của Tôi Sẽ Cho Bạn Lợi Nhuận Tốt Với Niềm Tin Hãy Tin Tưởng Bạn Cũng Có Thể Nói Chuyện Với Owner Của Tôi Không Vấn Đề|Cảm Ơn Rất Nhiều Cảm Ơn Vì Đã Tin Tưởng Tôi Và Đội Của Tôi Nếu Chúa Muốn Hãy Giữ Niềm Tin Chúng Ta Sẽ Kiếm Lợi Nhuận Tốt Hàng Ngày Với Niềm Tin|Liên hệ Owner|Tín hiệu VIP Premium Hàng ngày 3-5 tín hiệu 1 tháng $50 6 tháng $110 1 năm $170 Trọn đời $230 Bạn muốn gói nào?|Gói:{v} Nói chuyện với owner để thanh toán Bro|Cảm ơn Bro Liên hệ owner cho VIP Owner: @JordanFx_551|Gõ /start"
D["id"]="Welcome to Green Pip Select Your Language|Terima Kasih Bro Mau Layanan Apa?|Manajemen Akun|Sinyal VIP Premium|Selamat Datang Bro Berapa Balance Akun Kamu?|Ok Sempurna Bagi Hasil 50/50 Ketik Ok Bro|Bro Broker Apa Yang Kamu Pakai? Exness Atau JustMarkets Atau Yang Mana?|Ok Bro Silakan Hubungi Owner Untuk Berbagi Detail Dengan Aman|Saya Menunggu Kamu Bro|Bro Kenapa Kamu Diam Kami Menunggu Kamu Kamu Minta Manajemen Akun Dan Tim Saya Sudah Siap Untuk Manajemen Akun Tolong Balas Bro|Lihat Saudaraku Jangan Khawatir Pekerjaan Ini Hanya Dilakukan Dengan Kepercayaan Kalau Tidak Ada Kepercayaan Pekerjaan Ini Tidak Akan Jalan Tolong Percaya Saya Dan Tim Saya Akan Memberi Kamu Profit Bagus Dari Market|Saudaraku Saya Dan Tim Saya Di Dalam Market 24 Jam Dan Insya Allah Saya Dan Tim Saya Akan Memberi Kamu Profit Bagus Dengan Kepercayaan Tetap Percaya Kamu Juga Bisa Bicara Dengan Owner Saya Tidak Masalah|Terima Kasih Banyak Terima Kasih Sudah Percaya Saya Dan Tim Saya Insya Allah Tetap Percaya Kita Akan Dapat Profit Bagus Setiap Hari Dengan Kepercayaan|Hubungi Owner|Sinyal VIP Premium Setiap Hari 3-5 Sinyal 1 Bulan $50 6 Bulan $110 1 Tahun $170 Seumur Hidup $230 Mau Plan Apa?|Plan:{v} Bicara Dengan Owner Untuk Bayar Bro|Terima Kasih Bro Hubungi Owner Untuk VIP Owner: @JordanFx_551|Ketik /start"
D["bn"]="Welcome to Green Pip Select Your Language|ধন্যবাদ ভাই কোন সার্ভিস চাও?|অ্যাকাউন্ট ম্যানেজমেন্ট|ভিআইপি প্রিমিয়াম সিগন্যাল|স্বাগতম ভাই তোমার অ্যাকাউন্টের ব্যালেন্স কত?|ঠিক আছে পারফেক্ট প্রফিট শেয়ার 50/50 লেখো Ok ভাই|ভাই তুমি কোন ব্রোকার ব্যবহার করছো? Exness নাকি JustMarkets নাকি কোনটা?|ঠিক আছে ভাই দয়া করে নিরাপদে ডিটেইলস শেয়ার করতে ওনারের সাথে যোগাযোগ করো|আমি তোমার জন্য অপেক্ষা করছি ভাই|ভাই তুমি কেন চুপ আছো আমরা তোমার জন্য অপেক্ষা করছি তুমি অ্যাকাউন্ট ম্যানেজমেন্ট চেয়েছিলে আর আমার টিম অ্যাকাউন্ট ম্যানেজমেন্টের জন্য তৈরি দয়া করে উত্তর দাও ভাই|দেখো ভাই চিন্তা করো না এই কাজ শুধু বিশ্বাস দিয়ে করা হয় বিশ্বাস না থাকলে এই কাজ চলবে না দয়া করে বিশ্বাস রাখো আমি আর আমার টিম তোমাকে মার্কেট থেকে ভালো প্রফিট এনে দেবো|ভাই আমি আর আমার টিম 24 ঘন্টা মার্কেটের ভিতরে আছি আর ইনশাআল্লাহ আমি আর আমার টিম বিশ্বাসের সাথে তোমাকে ভালো প্রফিট এনে দেবো বিশ্বাস রাখো তুমি আমার ওনারের সাথেও কথা বলতে পারো কোনো সমস্যা নেই|অনেক ধন্যবাদ আমাকে আর আমার টিমকে বিশ্বাস করার জন্য ইনশাআল্লাহ বিশ্বাস রাখো আমরা বিশ্বাসের সাথে প্রতিদিন ভালো প্রফিট কামাবো|ওনারের সাথে যোগাযোগ|ভিআইপি প্রিমিয়াম সিগন্যাল প্রতিদিন 3-5 সিগন্যাল 1 মাস $50 6 মাস $110 1 বছর $170 লাইফটাইম $230 কোন প্ল্যান চাও?|প্ল্যান:{v} পেমেন্টের জন্য ওনারের সাথে কথা বলো ভাই|ধন্যবাদ ভাই ভিআইপির জন্য ওনারের সাথে যোগাযোগ করো Owner: @JordanFx_551|লেখো /start"
D["fr"]="Welcome to Green Pip Select Your Language|Merci Bro Quel service tu veux?|Gestion de Compte|Signaux VIP Premium|Bienvenue Bro Combien est ton balance?|Ok Parfait Partage de profit 50/50 Tape Ok Bro|Bro Quel broker tu utilises? Exness ou JustMarkets ou lequel?|Ok Bro Contacte L Owner Pour Partager Tes Détails En Sécurité|Je t attends Bro|Bro Pourquoi Tu Es Silencieux Nous T Attendons Tu As Demandé La Gestion De Compte Et Mon Équipe Est Prête Pour La Gestion De Compte Réponds S Il Te Plaît Bro|Regarde Mon Frère Ne T Inquiète Pas Ce Travail Se Fait Seulement Avec La Confiance S Il N Y A Pas De Confiance Ce Travail Ne Marchera Pas S Il Te Plaît Aie Confiance Moi Et Mon Équipe Te Donnerons Un Bon Profit Du Marché|Mon Frère Moi Et Mon Équipe Sommes Dans Le Marché 24 Heures Et Si Dieu Le Veut Moi Et Mon Équipe Te Donnerons Un Bon Profit Avec Confiance Aie Confiance Tu Peux Aussi Parler Avec Mon Owner Pas De Problème|Merci Beaucoup Merci Pour Ta Confiance En Moi Et Mon Équipe Si Dieu Le Veut Garde La Confiance Nous Gagnerons Un Bon Profit Chaque Jour Avec Confiance|Contacter Owner|Signaux VIP Premium Chaque jour 3-5 signaux 1 mois $50 6 mois $110 1 an $170 À vie $230 Quel plan tu veux?|Plan:{v} Parle avec l owner pour le paiement Bro|Merci Bro Contacte l owner pour VIP Owner: @JordanFx_551|Tape /start"
D["ja"]="Welcome to Green Pip Select Your Language|ありがとう Bro どのサービスが欲しい？|アカウント管理|VIPプレミアムシグナル|ようこそ Bro あなたの口座のバランスはいくら？|Ok 完璧 利益分配 50/50 Ok と入力して Bro|Bro どのブローカーを使ってる？ Exness それとも JustMarkets それともどれ？|Ok Bro 詳細を安全に共有するためにオーナーに連絡して|待ってるよ Bro|Bro なんで黙ってるの？ 僕たちは君を待ってるよ 君はアカウント管理を頼んだよね 僕のチームはアカウント管理の準備ができてるよ 返事して Bro|見て 兄弟 心配しないで この仕事は信頼だけでできるんだ 信頼がなければこの仕事はうまくいかないんだ 信じてくれ 僕と僕のチームはマーケットから良い利益をもたらすよ|兄弟 僕と僕のチームは24時間マーケットの中にいるよ 神の御心で 僕と僕のチームは信頼と共に良い利益をもたらすよ 信じてくれ 僕のオーナーとも話せるよ 問題ないよ|本当にありがとう 僕と僕のチームを信じてくれて 神の御心で 信頼を保ってくれ 信頼と共に毎日良い利益を得よう|オーナーに連絡|VIPプレミアムシグナル 毎日 3-5シグナル 1ヶ月 $50 6ヶ月 $110 1年 $170 生涯 $230 どのプランが欲しい？|プラン:{v} 支払いのためにオーナーと話して Bro|ありがとう Bro VIPのためにオーナーに連絡して Owner: @JordanFx_551|入力 /start"
D["ru"]="Welcome to Green Pip Select Your Language|Спасибо Бро Какую услугу хочешь?|Управление Счетом|VIP Премиум Сигналы|Добро пожаловать Бро Какой у тебя баланс?|Ок Идеально Доля прибыли 50/50 Напиши Ok Бро|Бро Какого брокера ты используешь? Exness или JustMarkets или какого?|Ок Бро Свяжись С Owner Чтобы Безопасно Передать Детали|Жду тебя Бро|Бро Почему Ты Молчишь Мы Ждем Тебя Ты Просил Управление Счетом И Моя Команда Готова К Управлению Счетом Ответь Пожалуйста Бро|Смотри Брат Не Переживай Эта Работа Делается Только На Доверии Если Нет Доверия Эта Работа Не Пойдет Пожалуйста Верь Я И Моя Команда Дадим Тебе Хорошую Прибыль С Рынка|Брат Я И Моя Команда В Рынке 24 Часа И Если Бог Даст Я И Моя Команда Дадим Тебе Хорошую Прибыль С Доверием Верь Ты Также Можешь Поговорить С Моим Owner Нет Проблем|Спасибо Большое Спасибо За Доверие Ко Мне И Моей Команде Если Бог Даст Сохрани Доверие Мы Будем Зарабатывать Хорошую Прибыль Каждый День С Доверием|Связаться с Owner|VIP Премиум Сигналы Каждый день 3-5 сигналов 1 месяц $50 6 месяцев $110 1 год $170 Навсегда $230 Какой план хочешь?|План:{v} Поговори с owner для оплаты Бро|Спасибо Бро Свяжись с owner для VIP Owner: @JordanFx_551|Напиши /start"
D["tr"]="Welcome to Green Pip Select Your Language|Teşekkürler Bro Hangi hizmeti istiyorsun?|Hesap Yönetimi|VIP Premium Sinyaller|Hoş geldin Bro Hesabının balance ne kadar?|Tamam Mükemmel Kar paylaşımı 50/50 Yaz Ok Bro|Bro Hangi broker kullanıyorsun? Exness mi JustMarkets mi hangisi?|Tamam Bro Detayları Güvenli Paylaşmak İçin Owner İle İletişime Geç|Seni bekliyorum Bro|Bro Neden Sessizsin Seni Bekliyoruz Hesap Yönetimi İstedin Ve Ekibim Hesap Yönetimi İçin Hazır Lütfen Cevap Ver Bro|Bak Kardeşim Merak Etme Bu İş Sadece Güvenle Yapılır Güven Ol"
T={}
for _l in LANGS:
    T[_l]={}
    _v=D[_l].split("|")
    for i,_k in enumerate(KEYS):
        T[_l][_k]=_v[i]
def txt(l,k):
    d=T.get(l)
    if d is None:
        d=T["en"]
    return d.get(k,T["en"].get(k,""))
M=["Good Morning Friends Ready? Today New Signals Coming","Account Management Available Bro","Attention Traders Big News Coming","Market Running Well Today Stay With Green Pip","Good Night Friends Tomorrow Trade Again","Happy Weekend Friends Rest Well","Happy Sunday Tonight Market Open Ready Bro"]
async def send_ch(b,t):
    try:
        await b.bot.send_message(chat_id=CHANNEL_ID,text=t)
    except Exception as e:
        print(e)
def kb_lang():
    kb=[]
    it=list(LANGS.items())
    for i in range(0,len(it),2):
        r=[InlineKeyboardButton(it[i][1],callback_data="lang_"+it[i][0])]
        if i+1<len(it):
            r.append(InlineKeyboardButton(it[i+1][1],callback_data="lang_"+it[i+1][0]))
        kb.append(r)
    return InlineKeyboardMarkup(kb)
async def reminder_task(c,chat_id,lang):
    await asyncio.sleep(3600)
    try:
        if c.user_data.get("step") in ["wait_trust","trust_confirm"]:
            await c.bot.send_message(chat_id=chat_id,text=txt(lang,"reminder"))
    except Exception:
        pass
async def start(u,c):
    UD=c.user_data
    UD.clear()
    UD["step"]="wait_lang"
    await u.message.reply_text(txt("en","welcome_top")+"\n\n"+VERSION,reply_markup=kb_lang())
    try:
        await c.bot.send_message(OWNER_ID,"New Person Came @"+str(u.message.from_user.username)+" Name: "+str(u.message.from_user.first_name))
    except Exception:
        pass
async def on_btn(u,c):
    q=u.callback_query
    await q.answer()
    d=q.data
    UD=c.user_data
    lang=UD.get("lang","en")
    if d.startswith("lang_"):
        nl=d.split("_",1)[1].strip()
        lang=nl if nl in T else "en"
        UD["lang"]=lang
        UD["step"]="service"
        kb=[[InlineKeyboardButton(txt(lang,"acc_btn"),callback_data="svc_acc")],[InlineKeyboardButton(txt(lang,"vip_btn"),callback_data="svc_vip")]]
        try:
            await q.edit_message_text(txt(lang,"choose_service"),reply_markup=InlineKeyboardMarkup(kb))
        except Exception:
            await q.message.reply_text(txt(lang,"choose_service"),reply_markup=InlineKeyboardMarkup(kb))
    elif d=="svc_acc":
        UD["step"]="equity"
        await q.message.reply_text(txt(lang,"acc_welcome"))
    elif d=="svc_vip":
        UD["step"]="vip"
        await q.message.reply_text(txt(lang,"vip_welcome"))
def is_trust_q(t):
    low=t.lower()
    keys=["trust","how can","kaise","kivabe","comment","como","nasıl","hogyan","kako","як","как","bharosa","yaqeen","biswas","percaya","confia","tin","dov","güven","bíz","اعتماد","اثق","भरोसा","विश्वास","信じ","?"]
    return any(k in low for k in keys)
def is_trust_yes(t):
    low=t.lower()
    keys=["i trust","trust you","i believe","mujhe yaqeen","mujhe bharosa","biswas kori","percaya","ok i trust","yes i trust","theek hai","thik hai","ok mujhe","yaqeen hai","bharosa hai","اعتماد","وثقت","विश्वास है","भरोसा है","i will talk","talk to owner","owner se baat","ok i will","ok bro","okay","ok"]
    return any(k in low for k in keys)
async def on_msg(u,c):
    UD=c.user_data
    lang=UD.get("lang","en")
    step=UD.get("step")
    text=(u.message.text or "").strip()
    if not step:
        return
    if step=="equity":
        UD["equity"]=text
        UD["step"]="profit_ok"
        await u.message.reply_text(txt(lang,"profit_msg"))
        try:
            await c.bot.send_message(OWNER_ID,"New Client Balance: "+text+" @"+str(u.message.from_user.username)+" Lang:"+lang)
        except Exception:
            pass
        return
    if step=="profit_ok":
        UD["step"]="broker_wait"
        await u.message.reply_text(txt(lang,"broker_q"))
        return
    if step=="broker_wait":
        UD["broker"]=text
        UD["step"]="wait_trust"
        await u.message.reply_text(txt(lang,"login_msg"))
        try:
            await c.bot.send_message(OWNER_ID,"Client Broker: "+text+" @"+str(u.message.from_user.username))
        except Exception:
            pass
        asyncio.create_task(reminder_task(c,u.message.chat_id,lang))
        return
    if step=="wait_trust":
        if is_trust_yes(text):
            kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
            await u.message.reply_text(txt(lang,"trust_thanks"),reply_markup=InlineKeyboardMarkup(kb))
            try:
                m="New Client Trusted @"+str(u.message.from_user.username)+" Balance:"+str(UD.get("equity"))+" Broker:"+str(UD.get("broker"))+" Lang:"+lang
                await c.bot.send_message(OWNER_ID,m)
            except Exception:
                pass
            UD["step"]="done"
            return
        if is_trust_q(text):
            await u.message.reply_text(txt(lang,"trust_guide"))
            UD["step"]="trust_confirm"
            asyncio.create_task(reminder_task(c,u.message.chat_id,lang))
            return
        await u.message.reply_text(txt(lang,"waiting"))
        return
    if step=="trust_confirm":
        if is_trust_yes(text):
            kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
            await u.message.reply_text(txt(lang,"trust_thanks"),reply_markup=InlineKeyboardMarkup(kb))
            try:
                m="New Client Trusted @"+str(u.message.from_user.username)+" Balance:"+str(UD.get("equity"))+" Broker:"+str(UD.get("broker"))+" Lang:"+lang
                await c.bot.send_message(OWNER_ID,m)
            except Exception:
                pass
            UD["step"]="done"
            return
        if is_trust_q(text):
            kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
            await u.message.reply_text(txt(lang,"trust_guide2"),reply_markup=InlineKeyboardMarkup(kb))
            UD["step"]="trust_confirm2"
            return
        return
    if step=="trust_confirm2":
        if is_trust_yes(text) or is_trust_q(text):
            kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
            await u.message.reply_text(txt(lang,"trust_thanks"),reply_markup=InlineKeyboardMarkup(kb))
            try:
                m="New Client Trusted 2nd Time @"+str(u.message.from_user.username)+" Balance:"+str(UD.get("equity"))+" Broker:"+str(UD.get("broker"))+" Lang:"+lang
                await c.bot.send_message(OWNER_ID,m)
            except Exception:
                pass
            UD["step"]="done"
            return
        return
    if step=="vip":
        UD["plan"]=text
        UD["step"]="vip_done"
        await u.message.reply_text(txt(lang,"vip_pay").format(v=text))
        try:
            await c.bot.send_message(OWNER_ID,"New VIP Plan: "+text+" @"+str(u.message.from_user.username)+" Lang:"+lang)
        except Exception:
            pass
        return
    if step=="vip_done":
        kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
        await u.message.reply_text(txt(lang,"vip_done"),reply_markup=InlineKeyboardMarkup(kb))
        UD["step"]="done"
        return
async def post_init(b):
    tz=pytz.timezone("Asia/Karachi")
    sc=AsyncIOScheduler(timezone=tz)
    jobs=[(6,30,0),(12,0,1),(14,0,2),(18,0,3),(23,0,4)]
    for h,mi,idx in jobs:
        sc.add_job(lambda i=idx: asyncio.create_task(send_ch(b,M[i])),'cron',hour=h,minute=mi,day_of_week='mon,tue,wed,thu,fri')
    sc.add_job(lambda: asyncio.create_task(send_ch(b,M[5])),'cron',hour=10,minute=0,day_of_week='sat')
    sc.add_job(lambda: asyncio.create_task(send_ch(b,M[6])),'cron',hour=15,minute=0,day_of_week='sun')
    sc.start()
def main():
    import threading
    port=int(os.environ.get("PORT",10000))
    threading.Thread(target=lambda: app.run(host="0.0.0.0",port=port),daemon=True).start()
    bot=Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    bot.add_handler(CommandHandler("start",start))
    bot.add_handler(CallbackQueryHandler(on_btn))
    bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,on_msg))
    bot.run_polling()
if __name__=="__main__":
    main()
