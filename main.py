import os,asyncio
from flask import Flask
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,ContextTypes,MessageHandler,filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz
BOT_TOKEN="9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID=8635272928
CHANNEL_ID=-1001234567890
VERSION="V16-FINAL"
app=Flask(__name__)
@app.route('/')
def home():
    return "Bot V16 Final"
LANGS={"en":"English","ar":"العربية","fa":"فارسی","es":"Español","vi":"Tiếng Việt","id":"Indonesian","bn":"বাংলা","fr":"Français","ja":"日本語","ru":"Русский","tr":"Türkçe","hu":"Magyar","hi":"हिन्दी"}
KEYS=["welcome_top","choose_service","acc_btn","vip_btn","acc_welcome","profit_msg","broker_q","waiting","trust_guide","trust_thanks","owner_btn","vip_welcome","vip_pay","vip_done","general","reminder"]
D={}
D["en"]="Welcome to Green Pip Select Your Language|Thank You Bro Which Service Do You Want?|Account Management|VIP Premium Signals|Welcome How Much Is Your Account Equity?|Ok Perfect Profit Share 50/50 Type Ok Bro|Which Broker Do You Use Bro? Exness JustMarkets FBS XM OctaFX|I Am Waiting For You Bro|Bro I Understand You Are Asking How Can I Trust You? Trust Me Bro Me And My Team Are Professional Trader If You Dont Believe Talk To My Owner|Thanks For Trusting Bro You Trusted Me And My Team Now Send Your Details To My Owner So Your Work Will Start|Contact Owner|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Which Plan Do You Want?|Plan:{v} Talk To Owner For Payment Bro|Thanks Bro Contact Owner For VIP Owner: @JordanFx_551|Type /start|You Selected Account Management Why Are You Silent Bro?"
D["ar"]="Welcome to Green Pip Select Your Language|شكرا أخي أي خدمة تريد؟|إدارة الحساب|إشارات VIP المميزة|أهلا كم هو رأس مال حسابك؟|حسنا ممتاز تقسيم الأرباح 50/50 اكتب حسنا أخي|أي وسيط تستخدم أخي؟ Exness JustMarkets FBS XM OctaFX|أنا أنتظرك أخي|أخي أفهم أنك تسأل كيف يمكنني أن أثق بك؟ ثق بي أخي أنا وفريقي متداولون محترفون إذا لم تصدق تحدث مع المالك|شكرا لثقتك أخي لقد وثقت بي وبفريقي الآن أرسل تفاصيلك إلى المالك ليبدأ عملك|تواصل مع المالك|إشارات VIP المميزة يوميا 3-5 إشارات شهر واحد $50 6 أشهر $110 سنة واحدة $170 مدى الحياة $230 أي خطة تريد؟|الخطة:{v} تحدث مع المالك للدفع أخي|شكرا أخي تواصل مع المالك لـ VIP Owner: @JordanFx_551|اكتب /start|لقد اخترت إدارة الحساب لماذا أنت صامت أخي؟"
D["fa"]="Welcome to Green Pip Select Your Language|ممنون برادر کدام سرویس را می خواهی؟|مدیریت حساب|سیگنال های ویژه VIP|خوش آمدی موجودی حسابت چقدر است؟|باشه عالی تقسیم سود 50/50 بنویس باشه برادر|کدام بروکر استفاده می کنی برادر؟ Exness JustMarkets FBS XM OctaFX|منتظرت هستم برادر|برادر می فهمم می پرسی چطور می توانم به تو اعتماد کنم؟ به من اعتماد کن برادر من و تیمم تریدر حرفه ای هستیم اگر باور نمی کنی با مالکم حرف بزن|ممنون بابت اعتمادت برادر تو به من و تیمم اعتماد کردی حالا جزئیاتت را به مالکم بفرست تا کارت شروع شود|تماس با مالک|سیگنال های ویژه VIP روزانه 3-5 سیگنال 1 ماه $50 6 ماه $110 1 سال $170 مادام العمر $230 کدام پلن را می خواهی؟|پلن:{v} برای پرداخت با مالک حرف بزن برادر|ممنون برادر برای VIP با مالک تماس بگیر Owner: @JordanFx_551|بنویس /start|مدیریت حساب را انتخاب کردی چرا ساکتی برادر؟"
D["es"]="Welcome to Green Pip Select Your Language|Gracias Bro ¿Qué servicio quieres?|Gestión de Cuenta|Señales VIP Premium|Bienvenido ¿Cuánto es el equity de tu cuenta?|Ok Perfecto Reparto de ganancias 50/50 Escribe Ok Bro|¿Qué broker usas Bro? Exness JustMarkets FBS XM OctaFX|Te estoy esperando Bro|Bro Entiendo que preguntas ¿Cómo puedo confiar en ti? Confía en mí Bro Yo y mi equipo somos traders profesionales Si no crees habla con mi owner|Gracias por confiar Bro Confiaste en mí y en mi equipo Ahora envía tus detalles a mi owner para que empiece tu trabajo|Contactar Owner|Señales VIP Premium Diario 3-5 señales 1 mes $50 6 meses $110 1 año $170 De por vida $230 ¿Qué plan quieres?|Plan:{v} Habla con el owner para el pago Bro|Gracias Bro Contacta al owner para VIP Owner: @JordanFx_551|Escribe /start|Elegiste gestión de cuenta ¿Por qué estás en silencio Bro?"
D["vi"]="Welcome to Green Pip Select Your Language|Cảm ơn Bro Bạn muốn dịch vụ nào?|Quản Lý Tài Khoản|Tín Hiệu VIP Premium|Chào mừng Vốn tài khoản của bạn bao nhiêu?|Ok Tuyệt vời Chia lợi nhuận 50/50 Gõ Ok Bro|Bạn dùng broker nào Bro? Exness JustMarkets FBS XM OctaFX|Tôi đang đợi bạn Bro|Bro Tôi hiểu bạn đang hỏi Làm sao tôi tin bạn được? Hãy tin tôi Bro Tôi và đội của tôi là trader chuyên nghiệp Nếu bạn không tin hãy nói chuyện với owner của tôi|Cảm ơn vì đã tin tưởng Bro Bạn đã tin tôi và đội của tôi Bây giờ gửi thông tin của bạn cho owner của tôi để công việc của bạn bắt đầu|Liên hệ Owner|Tín hiệu VIP Premium Hàng ngày 3-5 tín hiệu 1 tháng $50 6 tháng $110 1 năm $170 Trọn đời $230 Bạn muốn gói nào?|Gói:{v} Nói chuyện với owner để thanh toán Bro|Cảm ơn Bro Liên hệ owner cho VIP Owner: @JordanFx_551|Gõ /start|Bạn đã chọn quản lý tài khoản Sao bạn im lặng Bro?"
D["id"]="Welcome to Green Pip Select Your Language|Terima Kasih Bro Mau Layanan Apa?|Manajemen Akun|Sinyal VIP Premium|Selamat Datang Berapa Equity Akun Kamu?|Ok Sempurna Bagi Hasil 50/50 Ketik Ok Bro|Broker Apa Yang Kamu Pakai Bro? Exness JustMarkets FBS XM OctaFX|Saya Menunggu Kamu Bro|Bro Saya Paham Kamu Bertanya Bagaimana Saya Bisa Percaya? Percaya Saya Bro Saya Dan Tim Saya Trader Profesional Kalau Kamu Tidak Percaya Bicara Dengan Owner Saya|Terima Kasih Sudah Percaya Bro Kamu Sudah Percaya Saya Dan Tim Saya Sekarang Kirim Detail Kamu Ke Owner Saya Supaya Kerja Kamu Mulai|Hubungi Owner|Sinyal VIP Premium Setiap Hari 3-5 Sinyal 1 Bulan $50 6 Bulan $110 1 Tahun $170 Seumur Hidup $230 Mau Plan Apa?|Plan:{v} Bicara Dengan Owner Untuk Bayar Bro|Terima Kasih Bro Hubungi Owner Untuk VIP Owner: @JordanFx_551|Ketik /start|Kamu Pilih Manajemen Kenapa Diam Bro?"
D["bn"]="Welcome to Green Pip Select Your Language|ধন্যবাদ ভাই কোন সার্ভিস চাও?|অ্যাকাউন্ট ম্যানেজমেন্ট|ভিআইপি প্রিমিয়াম সিগন্যাল|স্বাগতম তোমার অ্যাকাউন্টের ইকুইটি কত?|ঠিক আছে পারফেক্ট প্রফিট শেয়ার 50/50 লেখো Ok ভাই|কোন ব্রোকার ব্যবহার করো ভাই? Exness JustMarkets FBS XM OctaFX|আমি তোমার জন্য অপেক্ষা করছি ভাই|ভাই আমি বুঝতে পারছি তুমি জিজ্ঞেস করছো আমি কিভাবে বিশ্বাস করবো? বিশ্বাস রাখো ভাই আমি আর আমার টিম প্রফেশনাল ট্রেডার যদি বিশ্বাস না হয় আমার ওনারের সাথে কথা বলো|বিশ্বাস করার জন্য ধন্যবাদ ভাই তুমি আমার আর আমার টিমের উপর বিশ্বাস করেছো এখন তোমার ডিটেইলস আমার ওনারের কাছে পাঠাও যাতে তোমার কাজ শুরু হয়|ওনারের সাথে যোগাযোগ|ভিআইপি প্রিমিয়াম সিগন্যাল প্রতিদিন 3-5 সিগন্যাল 1 মাস $50 6 মাস $110 1 বছর $170 লাইফটাইম $230 কোন প্ল্যান চাও?|প্ল্যান:{v} পেমেন্টের জন্য ওনারের সাথে কথা বলো ভাই|ধন্যবাদ ভাই ভিআইপির জন্য ওনারের সাথে যোগাযোগ করো Owner: @JordanFx_551|লেখো /start|অ্যাকাউন্ট সিলেক্ট করেছিলে কেন চুপ ভাই?"
D["fr"]="Welcome to Green Pip Select Your Language|Merci Bro Quel service tu veux?|Gestion de Compte|Signaux VIP Premium|Bienvenue Combien est ton equity?|Ok Parfait Partage de profit 50/50 Tape Ok Bro|Quel broker tu utilises Bro? Exness JustMarkets FBS XM OctaFX|Je t attends Bro|Bro Je comprends tu demandes Comment je peux te faire confiance? Fais-moi confiance Bro Moi et mon équipe sommes des traders professionnels Si tu ne crois pas parle avec mon owner|Merci pour ta confiance Bro Tu as fait confiance à moi et à mon équipe Maintenant envoie tes détails à mon owner pour que ton travail commence|Contacter Owner|Signaux VIP Premium Chaque jour 3-5 signaux 1 mois $50 6 mois $110 1 an $170 À vie $230 Quel plan tu veux?|Plan:{v} Parle avec l owner pour le paiement Bro|Merci Bro Contacte l owner pour VIP Owner: @JordanFx_551|Tape /start|Tu as choisi la gestion Pourquoi tu es silencieux Bro?"
D["ja"]="Welcome to Green Pip Select Your Language|ありがとう Bro どのサービスが欲しい？|アカウント管理|VIPプレミアムシグナル|ようこそ あなたの口座のエクイティはいくら？|Ok 完璧 利益分配 50/50 Ok と入力して Bro|どのブローカーを使ってる Bro？ Exness JustMarkets FBS XM OctaFX|待ってるよ Bro|Bro 君がどうやって信じられるか聞いてるのは分かるよ 信じて Bro 僕と僕のチームはプロのトレーダーだよ 信じられないなら僕のオーナーと話して|信じてくれてありがとう Bro 君は僕と僕のチームを信じてくれた 今君の詳細を僕のオーナーに送って 仕事を始めよう|オーナーに連絡|VIPプレミアムシグナル 毎日 3-5シグナル 1ヶ月 $50 6ヶ月 $110 1年 $170 生涯 $230 どのプランが欲しい？|プラン:{v} 支払いのためにオーナーと話して Bro|ありがとう Bro VIPのためにオーナーに連絡して Owner: @JordanFx_551|入力 /start|管理を選んだのに なぜ黙ってるの Bro？"
D["ru"]="Welcome to Green Pip Select Your Language|Спасибо Бро Какую услугу хочешь?|Управление Счетом|VIP Премиум Сигналы|Добро пожаловать Какой у тебя equity счета?|Ок Идеально Доля прибыли 50/50 Напиши Ok Бро|Какого брокера ты используешь Бро? Exness JustMarkets FBS XM OctaFX|Жду тебя Бро|Бро Я понимаю ты спрашиваешь Как я могу тебе доверять? Доверься мне Бро Я и моя команда профессиональные трейдеры Если не веришь поговори с моим owner|Спасибо за доверие Бро Ты доверил мне и моей команде Теперь отправь свои данные моему owner чтобы началась твоя работа|Связаться с Owner|VIP Премиум Сигналы Каждый день 3-5 сигналов 1 месяц $50 6 месяцев $110 1 год $170 Навсегда $230 Какой план хочешь?|План:{v} Поговори с owner для оплаты Бро|Спасибо Бро Свяжись с owner для VIP Owner: @JordanFx_551|Напиши /start|Ты выбрал управление Почему молчишь Бро?"
D["tr"]="Welcome to Green Pip Select Your Language|Teşekkürler Bro Hangi hizmeti istiyorsun?|Hesap Yönetimi|VIP Premium Sinyaller|Hoş geldin Hesabının equity ne kadar?|Tamam Mükemmel Kar paylaşımı 50/50 Yaz Ok Bro|Hangi broker kullanıyorsun Bro? Exness JustMarkets FBS XM OctaFX|Seni bekliyorum Bro|Bro Anlıyorum Nasıl güvenebilirim diye soruyorsun? Bana güven Bro Ben ve ekibim profesyonel traderız İnanmıyorsan ownerim ile konuş|Güvenin için teşekkürler Bro Bana ve ekibime güvendin Şimdi işinin başlaması için detaylarını ownerime gönder|Owner İletişim|VIP Premium Sinyaller Her gün 3-5 sinyal 1 ay $50 6 ay $110 1 yıl $170 Ömür boyu $230 Hangi planı istiyorsun?|Plan:{v} Ödeme için owner ile konuş Bro|Teşekkürler Bro VIP için owner ile iletişime geç Owner: @JordanFx_551|Yaz /start|Yönetimi seçtin Neden sessizsin Bro?"
D["hu"]="Welcome to Green Pip Select Your Language|Köszönöm Bro Melyik szolgáltatást akarod?|Számlakezelés|VIP Prémium Jelek|Üdvözöllek Mennyi a számlád equityje?|Ok Tökéletes Profit megosztás 50/50 Írd Ok Bro|Melyik brókert használod Bro? Exness JustMarkets FBS XM OctaFX|Várlak Bro|Bro Értem azt kérdezed Hogyan bízhatok benned? Bízz bennem Bro Én és a csapatom profi traderek vagyunk Ha nem hiszed beszélj az owneremmel|Köszönöm a bizalmad Bro Bíztál bennem és a csapatomban Most küldd el az adataid az owneremnek hogy elkezdje a munkád|Kapcsolat Owner|VIP Prémium Jelek Naponta 3-5 jel 1 hónap $50 6 hónap $110 1 év $170 Örökre $230 Melyik tervet akarod?|Terv:{v} Beszélj az owneremmel a fizetésért Bro|Köszönöm Bro Kapcsolat az owneremmel VIP-ért Owner: @JordanFx_551|Írd /start|Számlakezelést választottál Miért hallgatsz Bro?"
D["hi"]="Welcome to Green Pip Select Your Language|धन्यवाद भाई कौन सी सर्विस चाहिए?|अकाउंट मैनेजमेंट|वीआईपी प्रीमियम सिग्नल|स्वागत है आपके अकाउंट की इक्विटी कितनी है?|ठीक है परफेक्ट प्रॉफिट शेयर 50/50 लिखो Ok भाई|कौन सा ब्रोकर इस्तेमाल करते हो भाई? Exness JustMarkets FBS XM OctaFX|मैं आपका इंतज़ार कर रहा हूँ भाई|भाई मैं समझ गया आप पूछ रहे हो मैं कैसे भरोसा कर सकता हूँ? भरोसा रखिए भाई मैं और मेरी टीम प्रोफेशनल ट्रेडर हैं अगर यकीन नहीं आ रहा तो मेरे ओनर से बात करो|भरोसा करने के लिए धन्यवाद भाई आपने मेरे और मेरी टीम पर भरोसा किया अब अपनी डिटेल्स मेरे ओनर को भेजो ताकि आपका काम शुरू हो|ओनर से संपर्क|वीआईपी प्रीमियम सिग्नल रोज 3-5 सिग्नल 1 महीना $50 6 महीना $110 1 साल $170 लाइफटाइम $230 कौन सा प्लान चाहिए?|प्लान:{v} पेमेंट के लिए ओनर से बात करो भाई|धन्यवाद भाई वीआईपी के लिए ओनर से संपर्क करो Owner: @JordanFx_551|लिखो /start|अकाउंट सेलेक्ट किया फिर चुप क्यों भाई?"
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
async def rem(b,c,l):
    await asyncio.sleep(3600)
    try:
        await b.send_message(chat_id=c,text=txt(l,"reminder"))
    except Exception as e:
        print(e)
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
    keys=["trust","bharosa","yaqeen","biswas","percaya","confia","tin","dov","güven","bíz","اعتماد","اثق","भरोसा","विश्वास","信じ","how can","kaise","kivabe","comment","como","como puedo","como confiar","nasıl","hogyan","kako","як","как"]
    return any(k in low for k in keys)
def is_trust_yes(t):
    low=t.lower()
    keys=["i trust","trust you","i believe","mujhe yaqeen","mujhe bharosa","biswas kori","percaya","i trust you bro","ok i trust","yes i trust","theek hai","thik hai","ok mujhe","i am trust","mein trust","main trust","yaqeen hai","bharosa hai","اعتماد","وثقت","विश्वास है","भरोसा है"]
    return any(k in low for k in keys)
async def on_msg(u,c):
    UD=c.user_data
    lang=UD.get("lang","en")
    step=UD.get("step")
    text=(u.message.text or "").strip()
    low=text.lower()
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
        UD["step"]="wait_trust"
        await u.message.reply_text(txt(lang,"waiting"))
        try:
            await c.bot.send_message(OWNER_ID,"Client Broker: "+text+" @"+str(u.message.from_user.username))
        except Exception:
            pass
        asyncio.create_task(rem(c.bot,u.message.chat_id,lang))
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
        await u.message.reply_text(txt(lang,"waiting"))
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
        await u.message.reply_text(txt(lang,"waiting"))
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
