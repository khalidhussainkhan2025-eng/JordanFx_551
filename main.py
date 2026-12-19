import os,asyncio
from flask import Flask
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,ContextTypes,MessageHandler,filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz
BOT_TOKEN="9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID=8635272928
CHANNEL_ID=-1001234567890
VERSION="V12-FINAL"
app=Flask(__name__)
@app.route('/')
def home():
    return "Bot V12 Final"
LANGS={"en":"English","ar":"Arabic","fa":"Persian","es":"Spanish","vi":"Vietnamese","id":"Indonesian","bn":"Bengali","fr":"French","ja":"Japanese","ru":"Russian","tr":"Turkish","hu":"Hungarian","hi":"Hindi"}
KEYS=["welcome_top","choose_service","acc_btn","vip_btn","acc_welcome","profit_msg","broker_q","details_q","waiting","reminder","trust","acc_done","owner_btn","vip_welcome","vip_pay","vip_done","general"]
D={}
D["en"]="Welcome to Green Pip Select Your Language|Thank You Bro Which Service Do You Want?|Account Management|VIP Premium Signals|Welcome How Much Is Your Account Equity?|Ok Perfect Profit Share 50/50 Type Ok Bro|Which Broker Do You Use Bro? Exness JustMarkets FBS XM OctaFX|Ok Send Me Account Details My Owner Will Start Work|I Am Waiting For You Bro|You Selected Account Management Why Are You Silent Bro?|Believe Me Bro Type I Trust You|Thanks Bro Talk To My Owner Owner: @JordanFx_551|Contact Owner|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Which Plan Do You Want?|Plan:{v} Talk To Owner For Payment Bro|Thanks Bro Contact Owner For VIP Owner: @JordanFx_551|Type /start"
D["ar"]="Welcome to Green Pip Select Your Language|Shukran Bro Ay Khidma Tureed?|Idarat Hisab|VIP Premium Isharat|Welcome Kam Ras Mal Hisabak?|Ok Perfect Profit Share 50/50 Type Ok Bro|Ay Wasit Tastaqdim Bro? Exness JustMarkets FBS XM OctaFX|Ok Arsil Tafasil Hisabak Malek Sayabda Amal|Ana Intizarak Bro|Idarat Ikhtart Limaza Samit Bro?|Saddiqni Bro Type I Trust You|Shukran Bro Kalam Ma Malik Owner: @JordanFx_551|Contact Malik|VIP Premium Isharat Daily 3-5 Isharat 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Ay Plan Tureed?|Plan:{v} Kalam Ma Malik Lil Dafa Bro|Shukran Bro Contact Malik Lil VIP Owner: @JordanFx_551|Type /start"
D["fa"]="Welcome to Green Pip Select Your Language|Mamnoon Bro Kodam Service Mikhaid?|Modiriyat Hesab|VIP Premium Signal|Welcome Mojudi Hesabat Cheghadr?|Ok Perfect Profit Share 50/50 Type Ok Bro|Kodam Broker Estefade Mikoni Bro? Exness JustMarkets FBS XM OctaFX|Ok Joziyat Hesab Beferest Malek Kar Shuru Mikonad|Montazer Hastam Bro|Modiriyat Entekhab Kardi Chera Saket Bro?|Etemad Kon Bro Type I Trust You|Mamnoon Bro Ba Malek Harf Bezan Owner: @JordanFx_551|Contact Malek|VIP Premium Signal Roz 3-5 Signal 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Kodam Plan Mikhaid?|Plan:{v} Ba Malek Harf Bezan Baraye Pardakht Bro|Mamnoon Bro Contact Malek Baraye VIP Owner: @JordanFx_551|Type /start"
D["es"]="Welcome to Green Pip Select Your Language|Gracias Bro Que Servicio Quieres?|Gestion Cuenta|VIP Premium Senales|Welcome Cuanto Es Tu Equity?|Ok Perfect Profit Share 50/50 Escribe Ok Bro|Que Broker Usas Bro? Exness JustMarkets FBS XM OctaFX|Ok Envia Detalles De Cuenta Mi Owner Empezara Trabajo|Te Estoy Esperando Bro|Gestion Elegiste Por Que Silencio Bro?|Creeme Bro Escribe I Trust You|Gracias Bro Habla Con Mi Owner Owner: @JordanFx_551|Contactar Owner|VIP Premium Senales Diario 3-5 Senales 1 Mes $50 6 Meses $110 1 Ano $170 Vida $230 Que Plan Quieres?|Plan:{v} Habla Con Owner Para Pago Bro|Gracias Bro Contacta Owner Para VIP Owner: @JordanFx_551|Escribe /start"
D["vi"]="Welcome to Green Pip Select Your Language|Cam On Bro Ban Muon Dich Vu Nao?|Quan Ly Tai Khoan|VIP Premium Tin Hieu|Welcome Von Cua Ban Bao Nhieu?|Ok Perfect Profit Share 50/50 Go Ok Bro|Ban Dung Broker Nao Bro? Exness JustMarkets FBS XM OctaFX|Ok Gui Thong Tin Tai Khoan Owner Se Bat Dau Lam Viec|Dang Doi Ban Bro|Ban Chon Quan Ly Sao Im Lang Bro?|Hay Tin Toi Bro Go I Trust You|Cam On Bro Noi Chuyen Voi Owner Cua Toi Owner: @JordanFx_551|Lien He Owner|VIP Premium Tin Hieu Hang Ngay 3-5 Tin Hieu 1 Thang $50 6 Thang $110 1 Nam $170 Tron Doi $230 Ban Muon Goi Nao?|Goi:{v} Noi Voi Owner De Thanh Toan Bro|Cam On Bro Lien He Owner Cho VIP Owner: @JordanFx_551|Go /start"
D["id"]="Welcome to Green Pip Select Your Language|Terima Kasih Bro Mau Layanan Apa?|Manajemen Akun|VIP Premium Sinyal|Welcome Berapa Equity Akun Kamu?|Ok Perfect Profit Share 50/50 Ketik Ok Bro|Broker Apa Yang Kamu Pakai Bro? Exness JustMarkets FBS XM OctaFX|Ok Kirim Detail Akun Owner Saya Akan Mulai Kerja|Menunggu Kamu Bro|Kamu Pilih Manajemen Kenapa Diam Bro?|Percaya Saya Bro Ketik I Trust You|Terima Kasih Bro Bicara Dengan Owner Saya Owner: @JordanFx_551|Hubungi Owner|VIP Premium Sinyal Setiap Hari 3-5 Sinyal 1 Bulan $50 6 Bulan $110 1 Tahun $170 Seumur Hidup $230 Mau Plan Apa?|Plan:{v} Bicara Dengan Owner Untuk Bayar Bro|Terima Kasih Bro Hubungi Owner Untuk VIP Owner: @JordanFx_551|Ketik /start"
D["bn"]="Welcome to Green Pip Select Your Language|Dhonnobad Bro Kon Service Chao?|Account Management|VIP Premium Signals|Welcome Tomar Account Equity Koto?|Ok Perfect Profit Share 50/50 Likho Ok Bro|Kon Broker Babohar Koro Bro? Exness JustMarkets FBS XM OctaFX|Ok Account Details Pathao Amar Owner Kaj Shuru Korbe|Ami Tomar Jonno Wait Korchi Bro|Account Select Korechile Keno Chup Bro?|Biswas Rakho Bro Likho I Trust You|Dhonnobad Bro Amar Owner Er Sathe Kotha Bolo Owner: @JordanFx_551|Contact Owner|VIP Premium Signals Daily 3-5 Signal 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Kon Plan Chao?|Plan:{v} Owner Er Sathe Kotha Bolo Payment Er Jonno Bro|Dhonnobad Bro Owner Ke Contact Koro VIP Er Jonno Owner: @JordanFx_551|Abar /start"
D["fr"]="Welcome to Green Pip Select Your Language|Merci Bro Quel Service Tu Veux?|Gestion Compte|VIP Premium Signaux|Welcome Combien Ton Equity?|Ok Perfect Profit Share 50/50 Tape Ok Bro|Quel Broker Tu Utilises Bro? Exness JustMarkets FBS XM OctaFX|Ok Envoie Details Compte Mon Owner Va Commencer Travail|Je T Attends Bro|Tu As Choisi Gestion Pourquoi Silence Bro?|Crois Moi Bro Tape I Trust You|Merci Bro Parle Avec Mon Owner Owner: @JordanFx_551|Contacter Owner|VIP Premium Signaux Chaque Jour 3-5 Signaux 1 Mois $50 6 Mois $110 1 An $170 Vie $230 Quel Plan Tu Veux?|Plan:{v} Parle Avec Owner Pour Paiement Bro|Merci Bro Contacte Owner Pour VIP Owner: @JordanFx_551|Tape /start"
D["ja"]="Welcome to Green Pip Select Your Language|Arigato Bro Dono Service Hoshii?|Account Kanri|VIP Premium Signal|Welcome Anata No Equity Ikura?|Ok Perfect Profit Share 50/50 Type Ok Bro|Dono Broker Tsukaemasu Ka Bro? Exness JustMarkets FBS XM OctaFX|Ok Account Shosai Okutte Owner Ga Shigoto Hajimeru|Matteiru Bro|Kanri Eranda No Ni Naze Shizuka Bro?|Shinjite Bro Type I Trust You|Arigato Bro Watashi No Owner To Hanashite Owner: @JordanFx_551|Owner Renraku|VIP Premium Signal Mainichi 3-5 Signal 1 Kagetsu $50 6 Kagetsu $110 1 Nen $170 Shogai $230 Dono Plan Hoshii?|Plan:{v} Shiharai No Tame Owner To Hanashite Bro|Arigato Bro VIP No Tame Owner Ni Renraku Shite Owner: @JordanFx_551|Type /start"
D["ru"]="Welcome to Green Pip Select Your Language|Spasibo Bro Kakuyu Uslugy Hochesh?|Upravlenie Schetom|VIP Premium Signaly|Welcome Kakoy Tvoy Equity?|Ok Perfect Profit Share 50/50 Napishi Ok Bro|Kakoy Broker Ty Ispolzuesh Bro? Exness JustMarkets FBS XM OctaFX|Ok Prishli Dannye Scheta Moy Owner Nachnet Rabotu|Zhdu Tebya Bro|Ty Vybral Upravlenie Pochemu Molchish Bro?|Pover Mne Bro Napishi I Trust You|Spasibo Bro Pogovori S Moim Owner Owner: @JordanFx_551|Svyazatsya Owner|VIP Premium Signaly Kazhdy Den 3-5 Signal 1 Mesyats $50 6 Mesyatsev $110 1 God $170 Navsegda $230 Kakoy Plan Hochesh?|Plan:{v} Pogovori S Owner Dlya Oplaty Bro|Spasibo Bro Svyazhis S Owner Dlya VIP Owner: @JordanFx_551|Napishi /start"
D["tr"]="Welcome to Green Pip Select Your Language|Tesekkurler Bro Hangi Hizmet Istiyorsun?|Hesap Yonetimi|VIP Premium Sinyaller|Welcome Hesap Equity Ne Kadar?|Ok Perfect Profit Share 50/50 Yaz Ok Bro|Hangi Broker Kullaniyorsun Bro? Exness JustMarkets FBS XM OctaFX|Ok Hesap Detaylarini Gonder Ownerim Ise Baslayacak|Bekliyorum Bro|Yonetim Sectin Neden Sessiz Bro?|Bana Inan Bro Yaz I Trust You|Tesekkurler Bro Ownerim Ile Konus Owner: @JordanFx_551|Owner Iletisim|VIP Premium Sinyaller Her Gun 3-5 Sinyal 1 Ay $50 6 Ay $110 1 Yil $170 Omur $230 Hangi Plan Istiyorsun?|Plan:{v} Odeme Icin Owner Ile Konus Bro|Tesekkurler Bro VIP Icin Owner Ile Iletisime Gec Owner: @JordanFx_551|Yaz /start"
D["hu"]="Welcome to Green Pip Select Your Language|Koszonon Bro Melyik Szolgaltatast Akarsz?|Szamlakezeles|VIP Premium Jelek|Welcome Mennyi A Szamla Equityd?|Ok Perfect Profit Share 50/50 Ird Ok Bro|Melyik Brokert Hasznalod Bro? Exness JustMarkets FBS XM OctaFX|Ok Kuldd El A Szamla Adatokat Ownerem Elkezdi Munka|Varlak Bro|Szamlakezelest Valasztottal Miert Hallgatsz Bro?|Higgy Nekem Bro Ird I Trust You|Koszonon Bro Beszelj Az Owneremmel Owner: @JordanFx_551|Kapcsolat Owner|VIP Premium Jelek Naponta 3-5 Jel 1 Honap $50 6 Honap $110 1 Ev $170 Orokre $230 Melyik Tervet Akarod?|Terv:{v} Beszelj Owneremmel Fizetesert Bro|Koszonon Bro Kapcsolat Owneremmel VIP Ert Owner: @JordanFx_551|Ird /start"
D["hi"]="Welcome to Green Pip Select Your Language|Dhanyawad Bro Kaun Si Service Chahiye?|Account Management|VIP Premium Signals|Welcome Aapke Account Ki Equity Kitni Hai?|Ok Perfect Profit Share 50/50 Likho Ok Bro|Kaun Sa Broker Use Karte Ho Bro? Exness JustMarkets FBS XM OctaFX|Ok Account Details Bhejo Mera Owner Kaam Shuru Kar Dega|Main Aapka Wait Kar Raha Hoon Bro|Account Select Kiya Phir Chup Kyun Bro?|Bharosa Rakhiye Bro Likho I Trust You|Dhanyawad Bro Mere Owner Se Baat Karo Owner: @JordanFx_551|Contact Owner|VIP Premium Signals Roz 3-5 Signal 1 Mahina $50 6 Mahina $110 1 Saal $170 Lifetime $230 Kaun Sa Plan Chahiye?|Plan:{v} Payment Ke Liye Owner Se Baat Karo Bro|Dhanyawad Bro VIP Ke Liye Owner Se Contact Karo Owner: @JordanFx_551|Likho /start"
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
        kb=[[InlineKeyboardButton(txt(lang,"acc_btn"),callback_data="svc_acc")],[InlineKeyboardButton(txt(lang,"vip_btn"),callback_data="svc_vip")]]
        await q.message.reply_text(txt(lang,"choose_service"),reply_markup=InlineKeyboardMarkup(kb))
    elif d=="svc_acc":
        UD["step"]="equity"
        await q.message.reply_text(txt(lang,"acc_welcome"))
    elif d=="svc_vip":
        UD["step"]="vip"
        await q.message.reply_text(txt(lang,"vip_welcome"))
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
        UD["step"]="details"
        await u.message.reply_text(txt(lang,"details_q"))
        try:
            await c.bot.send_message(OWNER_ID,"Client Broker: "+text+" @"+str(u.message.from_user.username))
        except Exception:
            pass
        asyncio.create_task(rem(c.bot,u.message.chat_id,lang))
        return
    if step=="details":
        UD["step"]="wait_trust"
        await u.message.reply_text(txt(lang,"waiting"))
        return
    if step=="wait_trust":
        UD["step"]="trust_yes"
        await u.message.reply_text(txt(lang,"trust"))
        return
    if step=="trust_yes":
        kb=[[InlineKeyboardButton(txt(lang,"owner_btn"),url="https://t.me/JordanFx_551")]]
        await u.message.reply_text(txt(lang,"acc_done"),reply_markup=InlineKeyboardMarkup(kb))
        try:
            m="New Client Full @"+str(u.message.from_user.username)+" Equity:"+str(UD.get("equity"))+" Broker:"+str(UD.get("broker"))+" Lang:"+lang
            await c.bot.send_message(OWNER_ID,m)
        except Exception:
            pass
        UD["step"]="done"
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
