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
VERSION = "V7-CHECKED"

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running V7!"

LANGS = {"en": "English", "ar": "Arabic", "fa": "Persian", "es": "Spanish", "vi": "Vietnamese", "id": "Indonesian", "bn": "Bengali", "fr": "French", "ja": "Japanese", "ru": "Russian", "tr": "Turkish", "hu": "Hungarian", "hi": "Hindi"}

T = {}
for _k in ["en","ar","fa","es","vi","id","bn","fr","ja","ru","tr","hu","hi"]:
    T[_k] = {}

# ENGLISH
T["en"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["en"]["choose_service"] = "Thank You For Choosing Me Bro\n\nWhich service do you want?"
T["en"]["acc_btn"] = "Account Management"
T["en"]["vip_btn"] = "VIP Premium Signals"
T["en"]["acc_welcome"] = "Welcome Bro\n\nHow Much Is Your Account Equity Bro?"
T["en"]["broker_q"] = "Okay Bro\nYour Equity: {v}\nProfit Share 50 / 50\n\nWhich Broker Do You Use Bro?"
T["en"]["details_q"] = "Okay Bro\nThanks For Trusting Me\nYour Broker: {v}\n\nSend Me Your Account Details"
T["en"]["waiting"] = "Okay Bro, I Am Waiting For You..."
T["en"]["reminder"] = "Bro, You Selected Account Management\nWhy Are You Silent?\nCome And Work With Our Team"
T["en"]["trust"] = "Bro, Believe Me\nMe And My Team Do Professional Work\nPlease Type - I Trust You"
T["en"]["acc_done"] = "Thank You For Trusting Me\nNow Talk To My Owner\nOwner: @JordanFx_551"
T["en"]["owner_btn"] = "Contact Owner"
T["en"]["vip_welcome"] = "Welcome To VIP\nDaily 3 To 5 Signals\nGold, BTC, EUR, GBP\n1 Month $50, 6 Months $110\n1 Year $170, Lifetime $230"
T["en"]["vip_pay"] = "Okay Bro\nYour Plan: {v}\nNow Talk To My Owner"
T["en"]["vip_done"] = "Thank You\nContact My Owner\nOwner: @JordanFx_551"
T["en"]["general"] = "Please type /start to start again."

# ARABIC
T["ar"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["ar"]["choose_service"] = "Shukran Bro\nAy Khidma Tureed?"
T["ar"]["acc_btn"] = "Idarat Al-Hisab"
T["ar"]["vip_btn"] = "Isharat VIP"
T["ar"]["acc_welcome"] = "Welcome Bro\nKam Ras Mal Hisabak Bro?"
T["ar"]["broker_q"] = "Okay Bro\nRas Malak: {v}\nProfit 50 / 50\nAy Wasit Tastaqdim?"
T["ar"]["details_q"] = "Okay Bro\nShukran Li Thiqatik\nWasitak: {v}\nArsil Tafasil Hisabak"
T["ar"]["waiting"] = "Okay Bro, Ana Fi Intizarak..."
T["ar"]["reminder"] = "Bro, Ikhtarta Idarat Al-Hisab\nLimatha Anta Samit?"
T["ar"]["trust"] = "Bro, Saddiqni\nAna Wa Farigi Naamal Bi Ihtiraf"
T["ar"]["acc_done"] = "Shukran Li Thiqatik\nTahadath Ma Maliki\nOwner: @JordanFx_551"
T["ar"]["owner_btn"] = "Ittasil Bi Al-Malik"
T["ar"]["vip_welcome"] = "Welcome To VIP\nYawmiyan 3-5 Isharat\n1 Shahr $50, 6 Ashhur $110\n1 Sana $170, Madal Hayat $230"
T["ar"]["vip_pay"] = "Okay Bro\nKhitattak: {v}\nTahadath Ma Maliki"
T["ar"]["vip_done"] = "Shukran\nIttasil Bi Maliki\nOwner: @JordanFx_551"
T["ar"]["general"] = "Iktub /start Lil Bidayah."

# PERSIAN - FIXED LINE
T["fa"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["fa"]["choose_service"] = "Mamnoon Bro\nKodam Service Mikhahei?"
T["fa"]["acc_btn"] = "Modiriyat Hesab"
T["fa"]["vip_btn"] = "Signal VIP"
T["fa"]["acc_welcome"] = "Welcome Bro\nMojudi Hesabet Cheghadr Ast Bro?"
T["fa"]["broker_q"] = "Okay Bro\nMojudi: {v}\nProfit 50 / 50\nAz Kodam Broker?"
T["fa"]["details_q"] = "Okay Bro\nMamnoon Az Etemadet\nBroker: {v}\nJoziyat Hesabet Ra Beferest"
T["fa"]["waiting"] = "Okay Bro, Montazer Shoma Hastam..."
T["fa"]["reminder"] = "Bro, Modiriyat Hesab Entekhab Kardi\nChera Saket Shodi?"
T["fa"]["trust"] = "Bro, Be Man Etemad Kon\nMan Va Teamam Herfei Kar Mikonim"
T["fa"]["acc_done"] = "Mamnoon Az Etemadet\nBa Malekam Sohbat Kon\nOwner: @JordanFx_551"
T["fa"]["owner_btn"] = "Tamas Ba Malek"
T["fa"]["vip_welcome"] = "Be VIP Khosh Amadi\nRozane 3-5 Signal\n1 Mah $50, 6 Mah $110\n1 Sal $170, Madam $230"
T["fa"]["vip_pay"] = "Okay Bro\nPlan: {v}\nBa Malekam Sohbat Kon"
T["fa"]["vip_done"] = "Mamnoon\nBa Malekam Tamas Begir\nOwner: @JordanFx_551"
T["fa"]["general"] = "Baraye Shorou /start Benevis."

# SPANISH
T["es"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["es"]["choose_service"] = "Gracias Por Elegirme Bro\nQue Servicio Quieres?"
T["es"]["acc_btn"] = "Gestion De Cuenta"
T["es"]["vip_btn"] = "Senales VIP Premium"
T["es"]["acc_welcome"] = "Welcome Bro\nCuanto Es Tu Equity Bro?"
T["es"]["broker_q"] = "Okay Bro\nTu Equity: {v}\nReparto 50 / 50\nQue Broker Usas Bro?"
T["es"]["details_q"] = "Okay Bro\nGracias Por Confiar\nTu Broker: {v}\nEnviame Datos De Tu Cuenta"
T["es"]["waiting"] = "Okay Bro, Te Estoy Esperando..."
T["es"]["reminder"] = "Bro, Elegiste Gestion De Cuenta\nPor Que Estas En Silencio?"
T["es"]["trust"] = "Bro, Creeme\nYo Y Mi Equipo Hacemos Trabajo Profesional"
T["es"]["acc_done"] = "Gracias Por Confiar\nAhora Habla Con Mi Owner\nOwner: @JordanFx_551"
T["es"]["owner_btn"] = "Contactar Owner"
T["es"]["vip_welcome"] = "Bienvenido A VIP\nDiario 3 A 5 Senales\n1 Mes $50, 6 Meses $110\n1 Ano $170, De Por Vida $230"
T["es"]["vip_pay"] = "Okay Bro\nTu Plan: {v}\nHabla Con Mi Owner"
T["es"]["vip_done"] = "Gracias\nContacta A Mi Owner\nOwner: @JordanFx_551"
T["es"]["general"] = "Escribe /start Para Empezar."

# VIETNAMESE
T["vi"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["vi"]["choose_service"] = "Cam On Bro Da Chon Toi\nBan Muon Dich Vu Nao?"
T["vi"]["acc_btn"] = "Quan Ly Tai Khoan"
T["vi"]["vip_btn"] = "Tin Hieu VIP"
T["vi"]["acc_welcome"] = "Welcome Bro\nVon Tai Khoan Cua Ban La Bao Nhieu Bro?"
T["vi"]["broker_q"] = "Okay Bro\nVon Cua Ban: {v}\nChia Loi Nhuan 50 / 50\nBan Dung Broker Nao?"
T["vi"]["details_q"] = "Okay Bro\nCam On Da Tin Tuong\nBroker: {v}\nGui Thong Tin Tai Khoan"
T["vi"]["waiting"] = "Okay Bro, Toi Dang Doi Ban..."
T["vi"]["reminder"] = "Bro, Ban Da Chon Quan Ly Tai Khoan\nSao Ban Im Lang Vay?"
T["vi"]["trust"] = "Bro, Hay Tin Toi\nToi Va Doi Lam Viec Chuyen Nghiep"
T["vi"]["acc_done"] = "Cam On Da Tin Tuong\nBay Gio Noi Chuyen Voi Owner\nOwner: @JordanFx_551"
T["vi"]["owner_btn"] = "Lien He Owner"
T["vi"]["vip_welcome"] = "Chao Mung Den VIP\nHang Ngay 3-5 Tin Hieu\n1 Thang $50, 6 Thang $110\n1 Nam $170, Tron Doi $230"
T["vi"]["vip_pay"] = "Okay Bro\nGoi Cua Ban: {v}\nNoi Chuyen Voi Owner"
T["vi"]["vip_done"] = "Cam On\nLien He Owner\nOwner: @JordanFx_551"
T["vi"]["general"] = "Go /start De Bat Dau Lai."

# INDONESIAN
T["id"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["id"]["choose_service"] = "Terima Kasih Sudah Pilih Saya Bro\nLayanan Apa Yang Kamu Mau?"
T["id"]["acc_btn"] = "Manajemen Akun"
T["id"]["vip_btn"] = "Sinyal VIP Premium"
T["id"]["acc_welcome"] = "Welcome Bro\nBerapa Equity Akun Kamu Bro?"
T["id"]["broker_q"] = "Okay Bro\nEquity Kamu: {v}\nBagi Profit 50 / 50\nBroker Apa Yang Kamu Pakai?"
T["id"]["details_q"] = "Okay Bro\nTerima Kasih Sudah Percaya\nBroker Kamu: {v}\nKirim Detail Akun Kamu"
T["id"]["waiting"] = "Okay Bro, Saya Menunggu Kamu..."
T["id"]["reminder"] = "Bro, Kamu Sudah Pilih Manajemen Akun\nKenapa Kamu Diam?"
T["id"]["trust"] = "Bro, Percaya Saya\nSaya Dan Tim Kerja Profesional"
T["id"]["acc_done"] = "Terima Kasih Sudah Percaya\nSekarang Bicara Dengan Owner Saya\nOwner: @JordanFx_551"
T["id"]["owner_btn"] = "Hubungi Owner"
T["id"]["vip_welcome"] = "Selamat Datang Di VIP\nTiap Hari 3-5 Sinyal\n1 Bulan $50, 6 Bulan $110\n1 Tahun $170, Seumur Hidup $230"
T["id"]["vip_pay"] = "Okay Bro\nPlan Kamu: {v}\nBicara Dengan Owner Saya"
T["id"]["vip_done"] = "Terima Kasih\nHubungi Owner Saya\nOwner: @JordanFx_551"
T["id"]["general"] = "Ketik /start Untuk Mulai Lagi."

# BENGALI
T["bn"]["welcome_lang"] = "Welcome Bro, Select Language"
T["bn"]["choose_service"] = "Dhonnobad Bro, Kon Service Chan?"
T["bn"]["acc_btn"] = "Account Management"
T["bn"]["vip_btn"] = "VIP Signals"
T["bn"]["acc_welcome"] = "Welcome Bro, Equity Koto?"
T["bn"]["broker_q"] = "Equity: {v}\nProfit 50/50\nKon Broker?"
T["bn"]["details_q"] = "Broker: {v}\nDetails Pathan"
T["bn"]["waiting"] = "Ami Wait Korchi"
T["bn"]["reminder"] = "Tumi Account Management Select Korechile"
T["bn"]["trust"] = "Biswas Rakhun, Amra Professional Kaj Kori"
T["bn"]["acc_done"] = "Dhonnobad, Owner Er Sathe Kotha Bolun\nOwner: @JordanFx_551"
T["bn"]["owner_btn"] = "Contact Owner"
T["bn"]["vip_welcome"] = "VIP Welcome\nDaily 3-5 Signal\n1 Mas $50, 6 Mas $110\n1 Saal $170, Lifetime $230"
T["bn"]["vip_pay"] = "Plan: {v}\nDhonnobad"
T["bn"]["vip_done"] = "Dhonnobad, Owner Er Sathe Contact Korun\nOwner: @JordanFx_551"
T["bn"]["general"] = "Abar /start Likhun"

# FRENCH
T["fr"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["fr"]["choose_service"] = "Merci De M Avoir Choisi Bro\nQuel Service Tu Veux?"
T["fr"]["acc_btn"] = "Gestion De Compte"
T["fr"]["vip_btn"] = "Signaux VIP Premium"
T["fr"]["acc_welcome"] = "Welcome Bro\nC Est Combien Ton Equity Bro?"
T["fr"]["broker_q"] = "Okay Bro\nTon Equity: {v}\nPartage 50 / 50\nTu Utilises Quel Broker?"
T["fr"]["details_q"] = "Okay Bro\nMerci De Ta Confiance\nTon Broker: {v}\nEnvoie Details De Ton Compte"
T["fr"]["waiting"] = "Okay Bro, Je T Attends..."
T["fr"]["reminder"] = "Bro, Tu As Choisi Gestion De Compte\nPourquoi Tu Es Silencieux?"
T["fr"]["trust"] = "Bro, Crois Moi\nMoi Et Mon Equipe On Fait Travail Pro"
T["fr"]["acc_done"] = "Merci De Ta Confiance\nParle A Mon Owner\nOwner: @JordanFx_551"
T["fr"]["owner_btn"] = "Contacter Owner"
T["fr"]["vip_welcome"] = "Bienvenue En VIP\nChaque Jour 3-5 Signaux\n1 Mois $50, 6 Mois $110\n1 An $170, A Vie $230"
T["fr"]["vip_pay"] = "Okay Bro\nTon Plan: {v}\nParle A Mon Owner"
T["fr"]["vip_done"] = "Merci\nContacte Mon Owner\nOwner: @JordanFx_551"
T["fr"]["general"] = "Tape /start Pour Recommencer."

# JAPANESE
T["ja"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["ja"]["choose_service"] = "Erande Kurete Arigato Bro\nDono Service Ga Hoshii?"
T["ja"]["acc_btn"] = "Account Kanri"
T["ja"]["vip_btn"] = "VIP Signal"
T["ja"]["acc_welcome"] = "Welcome Bro\nAccount No Equity Wa Ikura Bro?"
T["ja"]["broker_q"] = "Okay Bro\nAnata No Equity: {v}\nRieki 50 / 50\nDono Broker Wo Tsukatteiru?"
T["ja"]["details_q"] = "Okay Bro\nShinjite Kurete Arigato\nBroker: {v}\nAccount No Shosai Wo Okutte"
T["ja"]["waiting"] = "Okay Bro, Matteiru Yo..."
T["ja"]["reminder"] = "Bro, Account Kanri Wo Eranda Yo Ne\nDoshite Shizuka Nano?"
T["ja"]["trust"] = "Bro, Shinjite\nBoku To Team Wa Pro No Shigoto"
T["ja"]["acc_done"] = "Shinjite Kurete Arigato\nOwner To Hanashite\nOwner: @JordanFx_551"
T["ja"]["owner_btn"] = "Owner Ni Renraku"
T["ja"]["vip_welcome"] = "VIP E Yokoso\nMainichi 3-5 Signal\n1 Kagetsu $50, 6 Kagetsu $110\n1 Nen $170, Shogai $230"
T["ja"]["vip_pay"] = "Okay Bro\nAnata No Plan: {v}\nOwner To Hanashite"
T["ja"]["vip_done"] = "Arigato\nOwner Ni Renraku Shite\nOwner: @JordanFx_551"
T["ja"]["general"] = "Mou Ichido /start To Nyuryoku."

# RUSSIAN
T["ru"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["ru"]["choose_service"] = "Spasibo Chto Vybral Menya Bro\nKakuyu Uslugy Khochesh?"
T["ru"]["acc_btn"] = "Upravlenie Schetom"
T["ru"]["vip_btn"] = "VIP Signaly"
T["ru"]["acc_welcome"] = "Welcome Bro\nKakoy U Tebya Equity Bro?"
T["ru"]["broker_q"] = "Okay Bro\nTvoy Equity: {v}\nDelenie 50 / 50\nKakim Brokerom Polzueshsya?"
T["ru"]["details_q"] = "Okay Bro\nSpasibo Za Doverie\nTvoy Broker: {v}\nPrishli Dannye Scheta"
T["ru"]["waiting"] = "Okay Bro, Ya Zhdu Tebya..."
T["ru"]["reminder"] = "Bro, Ty Vybral Upravlenie Schetom\nPochemu Ty Molchish?"
T["ru"]["trust"] = "Bro, Pover Mne\nYa I Moya Komanda Delaem Prof Rabotu"
T["ru"]["acc_done"] = "Spasibo Za Doverie\nPogovori S Moim Owner\nOwner: @JordanFx_551"
T["ru"]["owner_btn"] = "Svyazatsya S Owner"
T["ru"]["vip_welcome"] = "Dobro Pozhalovat V VIP\nKazhdy Den 3-5 Signalov\n1 Mesyats $50, 6 Mesyatsev $110\n1 God $170, Navsegda $230"
T["ru"]["vip_pay"] = "Okay Bro\nTvoy Plan: {v}\nPogovori S Owner"
T["ru"]["vip_done"] = "Spasibo\nSvyazhis S Owner\nOwner: @JordanFx_551"
T["ru"]["general"] = "Napishi /start Chtoby Nachat."

# TURKISH
T["tr"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["tr"]["choose_service"] = "Beni Sectigin Icin Tesekkurler Bro\nHangi Hizmeti Istiyorsun?"
T["tr"]["acc_btn"] = "Hesap Yonetimi"
T["tr"]["vip_btn"] = "VIP Sinyaller"
T["tr"]["acc_welcome"] = "Welcome Bro\nHesap Equity In Ne Kadar Bro?"
T["tr"]["broker_q"] = "Okay Bro\nEquity In: {v}\nKar Paylasimi 50 / 50\nHangi Broker Kullaniyorsun?"
T["tr"]["details_q"] = "Okay Bro\nGuvendigine Tesekkurler\nBroker In: {v}\nHesap Bilgilerini Gonder"
T["tr"]["waiting"] = "Okay Bro, Seni Bekliyorum..."
T["tr"]["reminder"] = "Bro, Hesap Yonetimi Sectin\nNeden Sessizsin?"
T["tr"]["trust"] = "Bro, Bana Inan\nBen Ve Ekibim Profesyonel Calisiyoruz"
T["tr"]["acc_done"] = "Guvendigine Tesekkurler\nSimdi Owner Imla Konus\nOwner: @JordanFx_551"
T["tr"]["owner_btn"] = "Owner Ile Iletisim"
T["tr"]["vip_welcome"] = "VIP E Hos Geldin\nHer Gun 3-5 Sinyal\n1 Ay $50, 6 Ay $110\n1 Yil $170, Omur Boyu $230"
T["tr"]["vip_pay"] = "Okay Bro\nPlanin: {v}\nOwner Imla Konus"
T["tr"]["vip_done"] = "Tesekkurler\nOwner Imla Iletisime Gec\nOwner: @JordanFx_551"
T["tr"]["general"] = "Yeniden Baslamak Icin /start Yaz."

# HUNGARIAN
T["hu"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["hu"]["choose_service"] = "Koszonon Hogy Engem Valasztottal Bro\nMelyik Szolgaltatast Akarod?"
T["hu"]["acc_btn"] = "Szamlakezeles"
T["hu"]["vip_btn"] = "VIP Jelek"
T["hu"]["acc_welcome"] = "Welcome Bro\nMennyi A Szamlad Equity Je Bro?"
T["hu"]["broker_q"] = "Okay Bro\nEquity D: {v}\nProfit Megosztas 50 / 50\nMelyik Brokert Hasznalod?"
T["hu"]["details_q"] = "Okay Bro\nKoszonon Hogy Bizol Bennem\nBrokered: {v}\nKuldd El A Szamla Adataidat"
T["hu"]["waiting"] = "Okay Bro, Varlak..."
T["hu"]["reminder"] = "Bro, Szamlakezelest Valasztottal\nMiert Hallgatsz?"
T["hu"]["trust"] = "Bro, Higgy Nekem\nEn Es A Csapatom Profi Munkat Vegzunk"
T["hu"]["acc_done"] = "Koszonon A Bizalmat\nMost Beszelhetsz Az Owneremmel\nOwner: @JordanFx_551"
T["hu"]["owner_btn"] = "Kapcsolat Owner"
T["hu"]["vip_welcome"] = "Udv A VIP Ben\nNaponta 3-5 Jel\n1 Honap $50, 6 Honap $110\n1 Ev $170, Orokre $230"
T["hu"]["vip_pay"] = "Okay Bro\nTerved: {v}\nBeszelj Az Owneremmel"
T["hu"]["vip_done"] = "Koszonon\nVedd Fel A Kapcsolatot Az Owneremmel\nOwner: @JordanFx_551"
T["hu"]["general"] = "Ujrakezdeshez Ird Be: /start"

# HINDI
T["hi"]["welcome_lang"] = "Welcome To Green Pips Trading View\n\nBro, Select Your Language"
T["hi"]["choose_service"] = "Mujhe Chunne Ke Liye Dhanyawad Bro\nKaun Si Service Chahiye?"
T["hi"]["acc_btn"] = "Account Management"
T["hi"]["vip_btn"] = "VIP Premium Signals"
T["hi"]["acc_welcome"] = "Welcome Bro\nAapke Account Ki Equity Kitni Hai Bro?"
T["hi"]["broker_q"] = "Okay Bro\nAapki Equity: {v}\nProfit Share 50 / 50\nAap Kaun Sa Broker Use Karte Ho?"
T["hi"]["details_q"] = "Okay Bro\nTrust Karne Ke Liye Thanks\nAapka Broker: {v}\nApni Account Details Bhej Dijiye"
T["hi"]["waiting"] = "Okay Bro, Main Aapka Wait Kar Raha Hoon..."
T["hi"]["reminder"] = "Bro, Aapne Account Management Select Kiya Tha\nAap Kyun Khamosh Ho Gaye?"
T["hi"]["trust"] = "Bro, Bharosa Rakhiye\nMain Aur Meri Team Professional Kaam Karte Hain"
T["hi"]["acc_done"] = "Bharosa Karne Ke Liye Dhanyawad\nAb Mere Owner Se Baat Karein\nOwner: @JordanFx_551"
T["hi"]["owner_btn"] = "Contact Owner"
T["hi"]["vip_welcome"] = "VIP Mein Welcome\nRoz 3 Se 5 Signals\n1 Mahina $50, 6 Mahina $110\n1 Saal $170, Lifetime $230"
T["hi"]["vip_pay"] = "Okay Bro\nAapka Plan: {v}\nOwner Se Baat Karein"
T["hi"]["vip_done"] = "Dhanyawad\nOwner Se Contact Kijiye\nOwner: @JordanFx_551"
T["hi"]["general"] = "Dobara Shuru Karne Ke Liye /start Likhiye."

def txt(lang, key):
    d = T.get(lang)
    if d is None:
        d = T["en"]
    return d.get(key, T["en"].get(key, ""))

MSG_630 = "Good Morning All My Friends\nAre You Ready? New Signal Coming Soon"
MSG_12 = "Account Management Service Available\nContact Owner: @JordanFx_551"
MSG_2PM = "Attention Traders\nSome Big News Is Coming\nContact Owner: @JordanFx_551"
MSG_6PM = "Market Is Running Very Well Today\nOwner: @JordanFx_551"
MSG_11PM = "Good Night My All Dear Friends\nTomorrow We Will Trade Again"
MSG_SAT = "Happy Weekend To My All Friends"
MSG_SUN_3PM = "Happy Sunday\nToday Night Market Will Be Open\nContact Owner: @JordanFx_551"

async def send_channel(app_bot, text):
    try:
        await app_bot.bot.send_message(chat_id=CHANNEL_ID, text=text)
    except Exception as e:
        print(f"Channel send failed: {e}")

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
    await update.message.reply_text(txt("en", "welcome_lang") + f"\n\n{VERSION}", reply_markup=lang_keyboard())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    lang = context.user_data.get("lang", "en")
    if data.startswith("lang_"):
        new_lang = data.split("_", 1)[1].strip()
        if new_lang in T:
            lang = new_lang
            context.user_data["lang"] = lang
        else:
            lang = "en"
            context.user_data["lang"] = lang
        kb = [[InlineKeyboardButton(txt(lang, "acc_btn"), callback_data="svc_acc")], [InlineKeyboardButton(txt(lang, "vip_btn"), callback_data="svc_vip")]]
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
