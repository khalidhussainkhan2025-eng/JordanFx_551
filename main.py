import os,asyncio
from flask import Flask
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,ContextTypes,MessageHandler,filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz
BOT_TOKEN="9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID=8635272928
CHANNEL_ID=-1004456873702
VERSION="V21-FINAL-CHANNEL-ON"
app=Flask(__name__)
@app.route('/')
def home():
    return "Bot V21 Final Channel On"
LANGS={"en":"English","ar":"العربية","fa":"فارسی","es":"Español","vi":"Tiếng Việt","id":"Indonesian","bn":"বাংলা","fr":"Français","ja":"日本語","ru":"Русский","tr":"Türkçe","hu":"Magyar","hi":"हिन्दी"}
KEYS=["welcome_top","choose_service","acc_btn","vip_btn","acc_welcome","profit_msg","broker_q","login_msg","waiting","reminder","trust_guide","trust_thanks","owner_btn","vip_welcome","vip_pay","vip_done","general"]
D={}
D["en"]="Welcome to Green Pip Select Your Language|Thank You Bro Which Service Do You Want?|Account Management|VIP Premium Signals|Welcome How Much Is Your Account Equity?|Ok Perfect Profit Share 50/50 Type Ok Bro|Bro Which Broker Are You Using And Which Platform Are You Using MT4 Or MT5?|Ok Bro Please Contact Owner Directly To Share Your Details Safely, Do Not Share Password Here|Ok Bro I Am Waiting For You|Bro Why Are You Silent We Are Waiting For You You Asked For Account Management And My Team Is Ready For Your Account Management Please Reply Bro|Look My Brother This Work Is Done Only With Trust You Work With Our Team And Earn Good Profit Daily|Thank You So Much Thank You For Trusting My Team And God Willing Keep Trust We Will Earn Good Profit Daily With Trust Please Give Your Details To My Owner|Contact Owner|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Which Plan Do You Want?|Plan:{v} Talk To Owner For Payment Bro|Thanks Bro Contact Owner For VIP Owner: @JordanFx_551|Type /start"
D["ar"]="Welcome to Green Pip Select Your Language|شكرا أخي أي خدمة تريد؟|إدارة الحساب|إشارات VIP المميزة|أهلا كم هو رأس مال حسابك؟|حسنا ممتاز تقسيم الأرباح 50/50 اكتب حسنا أخي|أخي أي وسيط تستخدم وأي منصة تستخدم MT4 أم MT5؟|حسنا أخي تواصل مع المالك مباشرة لمشاركة التفاصيل بأمان، لا ترسل كلمة المرور هنا|أنا أنتظرك أخي|أوه أخي نحن في انتظارك لقد طلبت إدارة الحساب وفريقي جاهز لإدارة الحساب|أخي هذا العمل يتم فقط بالثقة مع الثقة فقط هناك فوز وبإذن الله ثق بي أنا وفريقي سنعطيك ربحا جيدا يوميا|شكرا لثقتك أرسل لي تفاصيل الحساب أعط التفاصيل لمالكي ليبدأ العمل|تواصل مع المالك|إشارات VIP المميزة يوميا 3-5 إشارات شهر واحد $50 6 أشهر $110 سنة واحدة $170 مدى الحياة $230 أي خطة تريد؟|الخطة:{v} تحدث مع المالك للدفع أخي|شكرا أخي تواصل مع المالك لـ VIP Owner: @JordanFx_551|اكتب /start"
D["fa"]="Welcome to Green Pip Select Your Language|ممنون برادر کدام سرویس را می خواهی؟|مدیریت حساب|سیگنال های ویژه VIP|خوش آمدی موجودی حسابت چقدر است؟|باشه عالی تقسیم سود 50/50 بنویس باشه برادر|برادر از کدام بروکر استفاده می کنی و از کدام پلتفرم استفاده می کنی MT4 یا MT5؟|باشه برادر لطفا مستقیم با مالک تماس بگیر تا جزئیات را امن بفرستی، رمز را اینجا نفرست|منتظرت هستم برادر|اوه برادر ما منتظر تو هستیم تو مدیریت حساب خواستی و تیمم برای مدیریت حساب آماده است|برادرم این کار فقط با اعتماد انجام می شود با اعتماد فقط برد است و به خواست خدا اعتماد کن من و تیمم روزانه سود خوبی به تو می دهیم|ممنون بابت اعتمادت جزئیات حساب را بفرست جزئیات را به مالکم بده تا کار را شروع کند|تماس با مالک|سیگنال های ویژه VIP روزانه 3-5 سیگنال 1 ماه $50 6 ماه $110 1 سال $170 مادام العمر $230 کدام پلن را می خواهی؟|پلن:{v} برای پرداخت با مالک حرف بزن برادر|ممنون برادر برای VIP با مالک تماس بگیر Owner: @JordanFx_551|بنویس /start"
D["es"]="Welcome to Green Pip Select Your Language|Gracias Bro ¿Qué servicio quieres?|Gestión de Cuenta|Señales VIP Premium|Bienvenido ¿Cuánto es el equity de tu cuenta?|Ok Perfecto Reparto de ganancias 50/50 Escribe Ok Bro|Bro ¿Qué broker estás usando y qué plataforma estás usando MT4 o MT5?|Ok Bro Por Favor Contacta Al Owner Directamente Para Compartir Tus Datos De Forma Segura, No Compartas Tu Contraseña Aquí|Te estoy esperando Bro|Oye Bro Te estamos esperando Pediste gestión de cuenta y mi equipo está listo para la gestión de cuenta|Hermano mío este trabajo solo se hace con confianza Con confianza solo hay victoria Y si Dios quiere ten confianza Yo y mi equipo te daremos una buena ganancia diaria|Gracias por confiar Envíame los detalles de la cuenta Dale los detalles a mi owner para que empiece a trabajar|Contactar Owner|Señales VIP Premium Diario 3-5 señales 1 mes $50 6 meses $110 1 año $170 De por vida $230 ¿Qué plan quieres?|Plan:{v} Habla con el owner para el pago Bro|Gracias Bro Contacta al owner para VIP Owner: @JordanFx_551|Escribe /start"
D["vi"]="Welcome to Green Pip Select Your Language|Cảm ơn Bro Bạn muốn dịch vụ nào?|Quản Lý Tài Khoản|Tín Hiệu VIP Premium|Chào mừng Vốn tài khoản của bạn bao nhiêu?|Ok Tuyệt vời Chia lợi nhuận 50/50 Gõ Ok Bro|Bro Bạn đang dùng broker nào và bạn đang dùng nền tảng nào MT4 hay MT5?|Ok Bro Vui Lòng Liên Hệ Owner Trực Tiếp Để Chia Sẻ Thông Tin An Toàn, Đừng Gửi Mật Khẩu Ở Đây|Tôi đang đợi bạn Bro|Này Bro Chúng tôi đang đợi bạn Bạn đã yêu cầu quản lý tài khoản và đội của tôi đã sẵn sàng cho quản lý tài khoản|Anh em ơi công việc này chỉ làm được bằng niềm tin Chỉ có niềm tin mới có chiến thắng Và nếu Chúa muốn hãy tin tưởng Tôi và đội của tôi sẽ cho bạn lợi nhuận tốt hàng ngày|Cảm ơn vì đã tin tưởng Gửi cho tôi chi tiết tài khoản Đưa chi tiết cho owner của tôi để bắt đầu làm việc|Liên hệ Owner|Tín hiệu VIP Premium Hàng ngày 3-5 tín hiệu 1 tháng $50 6 tháng $110 1 năm $170 Trọn đời $230 Bạn muốn gói nào?|Gói:{v} Nói chuyện với owner để thanh toán Bro|Cảm ơn Bro Liên hệ owner cho VIP Owner: @JordanFx_551|Gõ /start"
D["id"]="Welcome to Green Pip Select Your Language|Terima Kasih Bro Mau Layanan Apa?|Manajemen Akun|Sinyal VIP Premium|Selamat Datang Berapa Equity Akun Kamu?|Ok Sempurna Bagi Hasil 50/50 Ketik Ok Bro|Bro Broker Apa Yang Kamu Pakai Dan Platform Apa Yang Kamu Pakai MT4 Atau MT5?|Ok Bro Silakan Hubungi Owner Langsung Untuk Berbagi Detail Dengan Aman, Jangan Kirim Password Di Sini|Saya Menunggu Kamu Bro|O Bro Kami Menunggu Kamu Kamu Minta Manajemen Akun Dan Tim Saya Sudah Siap Untuk Manajemen Akun|Saudaraku Pekerjaan Ini Hanya Dilakukan Dengan Kepercayaan Dengan Kepercayaan Hanya Ada Kemenangan Dan Insya Allah Percayalah Saya Dan Tim Saya Akan Memberi Kamu Profit Bagus Setiap Hari|Terima Kasih Sudah Percaya Kirim Detail Akun Ke Saya Beri Detail Ke Owner Saya Supaya Dia Mulai Kerja|Hubungi Owner|Sinyal VIP Premium Setiap Hari 3-5 Sinyal 1 Bulan $50 6 Bulan $110 1 Tahun $170 Seumur Hidup $230 Mau Plan Apa?|Plan:{v} Bicara Dengan Owner Untuk Bayar Bro|Terima Kasih Bro Hubungi Owner Untuk VIP Owner: @JordanFx_551|Ketik /start"
D["bn"]="Welcome to Green Pip Select Your Language|ধন্যবাদ ভাই কোন সার্ভিস চাও?|অ্যাকাউন্ট ম্যানেজমেন্ট|ভিআইপি প্রিমিয়াম সিগন্যাল|স্বাগতম তোমার অ্যাকাউন্টের ইকুইটি কত?|ঠিক আছে পারফেক্ট প্রফিট শেয়ার 50/50 লেখো Ok ভাই|ভাই তুমি কোন ব্রোকার ব্যবহার করছো আর কোন প্ল্যাটফর্ম ব্যবহার করছো MT4 নাকি MT5?|ঠিক আছে ভাই দয়া করে নিরাপদে ডিটেইলস শেয়ার করতে সরাসরি ওনারের সাথে যোগাযোগ করো, এখানে পাসওয়ার্ড পাঠিও না|আমি তোমার জন্য অপেক্ষা করছি ভাই|ও ভাই আমরা তোমার জন্য অপেক্ষা করছি তুমি অ্যাকাউন্ট ম্যানেজমেন্ট চেয়েছিলে আর আমার টিম অ্যাকাউন্ট ম্যানেজমেন্টের জন্য তৈরি|আমার ভাই এই কাজ শুধু বিশ্বাস দিয়ে করা হয় বিশ্বাস দিয়েই জয় আছে আর ইনশাআল্লাহ বিশ্বাস রাখো আমি আর আমার টিম তোমাকে প্রতিদিন ভালো প্রফিট এনে দেবো|বিশ্বাস করার জন্য ধন্যবাদ আমাকে অ্যাকাউন্ট ডিটেইলস পাঠাও ডিটেইলস আমার ওনারকে দাও যাতে সে কাজ শুরু করে|ওনারের সাথে যোগাযোগ|ভিআইপি প্রিমিয়াম সিগন্যাল প্রতিদিন 3-5 সিগন্যাল 1 মাস $50 6 মাস $110 1 বছর $170 লাইফটাইম $230 কোন প্ল্যান চাও?|প্ল্যান:{v} পেমেন্টের জন্য ওনারের সাথে কথা বলো ভাই|ধন্যবাদ ভাই ভিআইপির জন্য ওনারের সাথে যোগাযোগ করো Owner: @JordanFx_551|লেখো /start"
D["fr"]="Welcome to Green Pip Select Your Language|Merci Bro Quel service tu veux?|Gestion de Compte|Signaux VIP Premium|Bienvenue Combien est ton equity?|Ok Parfait Partage de profit 50/50 Tape Ok Bro|Bro Quel broker tu utilises et quelle plateforme tu utilises MT4 ou MT5?|Ok Bro Contacte L Owner Directement Pour Partager Tes Détails En Sécurité, Ne Partage Pas Ton Mot De Passe Ici|Je t attends Bro|Oh Bro Nous t attendons Tu as demandé la gestion de compte et mon équipe est prête pour la gestion de compte|Mon frère ce travail se fait seulement avec la confiance Avec la confiance seulement il y a la victoire Et si Dieu le veut aie confiance Moi et mon équipe te donnerons un bon profit chaque jour|Merci pour ta confiance Envoie-moi les détails du compte Donne les détails à mon owner pour qu il commence à travailler|Contacter Owner|Signaux VIP Premium Chaque jour 3-5 signaux 1 mois $50 6 mois $110 1 an $170 À vie $230 Quel plan tu veux?|Plan:{v} Parle avec l owner pour le paiement Bro|Merci Bro Contacte l owner pour VIP Owner: @JordanFx_551|Tape /start"
D["ja"]="Welcome to Green Pip Select Your Language|ありがとう Bro どのサービスが欲しい？|アカウント管理|VIPプレミアムシグナル|ようこそ あなたの口座のエクイティはいくら？|Ok 完璧 利益分配 50/50 Ok と入力して Bro|Bro どのブローカーを使ってる？ どのプラットフォームを使ってる？ MT4 それとも MT5？|Ok Bro 詳細を安全に共有するためにオーナーに直接連絡して、ここでパスワードを送らないで|待ってるよ Bro|おい Bro 僕たちは君を待ってるよ 君はアカウント管理を頼んだよね 僕のチームはアカウント管理の準備ができてるよ|兄弟よ この仕事は信頼だけでできるんだ 信頼があってこそ勝利があるんだ 神の御心で 信じてくれ 僕と僕のチームは毎日君に良い利益をもたらすよ|信じてくれてありがとう アカウントの詳細を送って 詳細を僕のオーナーに渡して 仕事を始められるように|オーナーに連絡|VIPプレミアムシグナル 毎日 3-5シグナル 1ヶ月 $50 6ヶ月 $110 1年 $170 生涯 $230 どのプランが欲しい？|プラン:{v} 支払いのためにオーナーと話して Bro|ありがとう Bro VIPのためにオーナーに連絡して Owner: @JordanFx_551|入力 /start"
D["ru"]="Welcome to Green Pip Select Your Language|Спасибо Бро Какую услугу хочешь?|Управление Счетом|VIP Премиум Сигналы|Добро пожаловать Какой у тебя equity счета?|Ок Идеально Доля прибыли 50/50 Напиши Ok Бро|Бро Какого брокера ты используешь и какую платформу ты используешь MT4 или MT5?|Ок Бро Пожалуйста Свяжись С Owner Напрямую Чтобы Безопасно Передать Детали, Не Отправляй Пароль Здесь|Жду тебя Бро|Эй Бро Мы ждем тебя Ты просил управление счетом и моя команда готова к управлению счетом|Брат мой эта работа делается только на доверии Только с доверием есть победа И если Бог даст верь Я и моя команда будем давать тебе хорошую прибыль каждый день|Спасибо за доверие Пришли мне детали счета Отдай детали моему owner чтобы он начал работать|Связаться с Owner|VIP Премиум Сигналы Каждый день 3-5 сигналов 1 месяц $50 6 месяцев $110 1 год $170 Навсегда $230 Какой план хочешь?|План:{v} Поговори с owner для оплаты Бро|Спасибо Бро Свяжись с owner для VIP Owner: @JordanFx_551|Напиши /start"
D["tr"]="Welcome to Green Pip Select Your Language|Teşekkürler Bro Hangi hizmeti istiyorsun?|Hesap Yönetimi|VIP Premium Sinyaller|Hoş geldin Hesabının equity ne kadar?|Tamam Mükemmel Kar paylaşımı 50/50 Yaz Ok Bro|Bro Hangi broker kullanıyorsun ve hangi platform kullanıyorsun MT4 mü MT5 mi?|Tamam Bro Detayları Güvenli Paylaşmak İçin Lütfen Owner İle Doğrudan İletişime Geç, Şifreni Buraya Gönderme|Seni bekliyorum Bro|Hey Bro Seni bekliyoruz Hesap yönetimi istedin ve ekibim hesap yönetimi için hazır|Kardeşim bu iş sadece güvenle yapılır Güvenle sadece zafer vardır Ve Allah isterse güven Ben ve ekibim sana her gün güzel kar getireceğiz|Güvenin için teşekkürler Bana hesap detaylarını gönder Detayları ownerime ver işe başlasın|Owner İletişim|VIP Premium Sinyaller Her gün 3-5 sinyal 1 ay $50 6 ay $110 1 yıl $170 Ömür boyu $230 Hangi planı istiyorsun?|Plan:{v} Ödeme için owner ile konuş Bro|Teşekkürler Bro VIP için owner ile iletişime geç Owner: @JordanFx_551|Yaz /start"
D["hu"]="Welcome to Green Pip Select Your Language|Köszönöm Bro Melyik szolgáltatást akarod?|Számlakezelés|VIP Prémium Jelek|Üdvözöllek Mennyi a számlád equityje?|Ok Tökéletes Profit megosztás 50/50 Írd Ok Bro|Bro Melyik brókert használod és melyik platformot használod MT4 vagy MT5?|Ok Bro Kérlek Lépj Kapcsolatba Az Ownerrel Közvetlenül Hogy Biztonságosan Megoszd A Részleteket, Ne Küldd El A Jelszavad Itt|Várlak Bro|Hé Bro Várunk rád Számlakezelést kértél és a csapatom készen áll a számlakezelésre|Testvérem ez a munka csak bizalommal végezhető Csak bizalommal van győzelem És ha Isten is úgy akarja bízz Én és a csapatom minden nap jó profitot adunk neked|Köszönöm a bizalmad Küldd el nekem a számla adataid Add át az adatokat az owneremnek hogy elkezdje a munkát|Kapcsolat Owner|VIP Prémium Jelek Naponta 3-5 jel 1 hónap $50 6 hónap $110 1 év $170 Örökre $230 Melyik tervet akarod?|Terv:{v} Beszélj az owneremmel a fizetésért Bro|Köszönöm Bro Kapcsolat az owneremmel VIP-ért Owner: @JordanFx_551|Írd /start"
D["hi"]="Welcome to Green Pip Select Your Language|धन्यवाद भाई कौन सी सर्विस चाहिए?|अकाउंट मैनेजमेंट|वीआईपी प्रीमियम सिग्नल|स्वागत है आपके अकाउंट की इक्विटी कितनी है?|ठीक है परफेक्ट प्रॉफिट शेयर 50/50 लिखो Ok भाई|भाई आप कौन सा ब्रोकर इस्तेमाल करते हो और कौन सा प्लेटफॉर्म इस्तेमाल करते हो MT4 या MT5?|ठीक है भाई कृपया डिटेल्स सुरक्षित शेयर करने के लिए सीधे ओनर से संपर्क करें, यहाँ पासवर्ड मत भेजें|मैं आपका इंतज़ार कर रहा हूँ भाई|ओ भाई हम आपका इंतज़ार कर रहे हैं आपने अकाउंट मैनेजमेंट मांगी थी और मेरी टीम अकाउंट मैनेजमेंट के लिए तैयार है|मेरे भाई ये काम सिर्फ भरोसे के साथ किया जाता है भरोसे के साथ ही जीत है और गॉड विलिंग आप भरोसा रखिए मैं और मेरी टीम आपको डेली अच्छा खासा प्रॉफिट ला कर देगी|भरोसा करने के लिए धन्यवाद मुझे अकाउंट डिटेल्स भेजो डिटेल्स मेरे ओनर को दो ताकि वो काम शुरू करे|ओनर से संपर्क|वीआईपी प्रीमियम सिग्नल रोज 3-5 सिग्नल 1 महीना $50 6 महीना $110 1 साल $170 लाइफटाइम $230 कौन सा प्लान चाहिए?|प्लान:{v} पेमेंट के लिए ओनर से बात करो भाई|धन्यवाद भाई वीआईपी के लिए ओनर से संपर्क करो Owner: @JordanFx_551|लिखो /start"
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
    keys=["trust","bharosa","yaqeen","biswas","percaya","confia","tin","dov","güven","bíz","اعتماد","اثق","भरोसा","विश्वास","信じ","how can","kaise","kivabe","comment","como","como puedo","como confiar","nasıl","hogyan","kako","як","как","?"]
    return any(k in low for k in keys)
def is_trust_yes(t):
    low=t.lower()
    keys=["i trust","trust you","i believe","mujhe yaqeen","mujhe bharosa","biswas kori","percaya","ok i trust","yes i trust","theek hai","thik hai","ok mujhe","yaqeen hai","bharosa hai","اعتماد","وثقت","विश्वास है","भरोसा है","i trust","ok","okay","ok bro"]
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
            await c.bot.send_message(OWNER_ID,"New Client Equity: "+text+" @"+str(u.message.from_user.username)+" Lang:"+lang)
        except Exception:
            pass
        return
    if step=="profit_ok":
        UD["step"]="broker_wait"
        await u.message.reply_text(txt(lang,"broker_q"))
        return
    if step=="broker_wait":
        UD["broker"]=text
        UD["step"]="login_wait"
        await u.message.reply_text(txt(lang,"login_msg"))
        try:
            await c.bot.send_message(OWNER_ID,"Client Broker/Platform: "+text+" @"+str(u.message.from_user.username))
        except Exception:
            pass
        return
    if step=="login_wait":
        UD["step"]="wait_trust"
        UD["waiting_sent"]=False
        await u.message.reply_text(txt(lang,"waiting"))
        return
    if step=="wait_trust":
        if is_trust_yes(text):
            kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
            await u.message.reply_text(txt(lang,"trust_thanks"),reply_markup=InlineKeyboardMarkup(kb))
            try:
                m="New Client Trusted @"+str(u.message.from_user.username)+" Equity:"+str(UD.get("equity"))+" Broker:"+str(UD.get("broker"))+" Lang:"+lang
                await c.bot.send_message(OWNER_ID,m)
            except Exception:
                pass
            UD["step"]="done"
            return
        if is_trust_q(text):
            await u.message.reply_text(txt(lang,"trust_guide"))
            UD["step"]="trust_confirm"
            return
        if not UD.get("waiting_sent"):
            await u.message.reply_text(txt(lang,"waiting"))
            UD["waiting_sent"]=True
            return
        return
    if step=="trust_confirm":
        if is_trust_yes(text):
            kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
            await u.message.reply_text(txt(lang,"trust_thanks"),reply_markup=InlineKeyboardMarkup(kb))
            try:
                m="New Client Trusted @"+str(u.message.from_user.username)+" Equity:"+str(UD.get("equity"))+" Broker:"+str(UD.get("broker"))+" Lang:"+lang
                await c.bot.send_message(OWNER_ID,m)
            except Exception:
                pass
            UD["step"]="done"
            return
        if is_trust_q(text):
            await u.message.reply_text(txt(lang,"trust_guide"))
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
