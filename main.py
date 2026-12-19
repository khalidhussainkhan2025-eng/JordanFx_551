import os
import datetime
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

BOT_TOKEN = "9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w"
OWNER_ID = 8635272928
OWNER_USERNAME = "@JordanFx_551"
CHANNEL_ID = -1004456873702

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"

# ===== YEHI 12 LANGUAGES - JAISE PHOTO ME HAIN =====
LANGS = {
    "en": "English", "ar": "Arabic",
    "fa": "Persian", "es": "Spanish",
    "vi": "Vietnamese", "id": "Indonesian",
    "bn": "Bengali", "fr": "French",
    "ja": "Japanese", "ru": "Russian",
    "tr": "Turkish", "hu": "Hungarian"
}

T = {
"en": {
 "welcome": "Most Welcome To Green Pips Trading View 👋\n\nSelect Your Language",
 "choose_service": "Okay ✅\n\nWhich service do you want?\n1. Account Management Service\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nHow Much Is Your Account Equity?",
 "profit": "Okay ✅\nYour Equity: {v}\n\nProfit Share Will Be 50 / 50\n\nDo you agree?",
 "broker_q": "Okay ✅\n\nWhich Broker Are You Using?\nPlease type your broker name.\nExample: Exness, JustMarkets, FBS, XM...",
 "details_q": "Okay ✅\nBroker: {v}\n\nNow Please Send Your Details:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nI am waiting for you...\nPlease send your details. I will forward to my Owner.",
 "trust": "This platform and this service is done with trust, and victory comes only with trust. ❤️\n\nWe have many happy clients. Your account is safe with us.",
 "trust_btn": "I Trust You ✅ I Will Send Details",
 "wait_btn": "Okay, Wait ⏳", "trust_q_btn": "How Can I Trust You? 🤔",
 "acc_done": "Thank you so much for trusting me and my team. ❤️\n\nYour details have been sent to my Owner.\nMy Owner will discuss with you further.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals by Me and My Team:\nDaily 3 to 5 Signals Provided\n\n1 Month - $50\n6 Months - $110\n1 Year - $160\nLifetime - $230",
 "vip_pay": "Okay ✅\nYour Plan: {v}\n\nPlease Send Your Payment.\nAfter payment, send screenshot here.",
 "vip_wait": "Okay ✅\nI am waiting for you...\nPlease send payment screenshot to my Owner.",
 "trust_vip": "Thank you so much for trusting me and my team. ❤️\n\nThis platform is done with trust, and victory comes only with trust.\n\nMy Owner will discuss with you further.",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, I Will Send Payment ✅",
 "vip_done": "Thank you so much for trusting me and my team. ❤️\n\nYour screenshot / details have been sent to my Owner.\nMy Owner will discuss with you further.",
 "general": "Message sent to Owner ✅\nPlease type /start to start again."
},
"ar": {
 "welcome": "Most Welcome To Green Pips Trading View 👋\n\nSelect Your Language",
 "choose_service": "Okay ✅\n\nWhich service do you want?\n1. Account Management Service\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nHow Much Is Your Account Equity?",
 "profit": "Okay ✅\nYour Equity: {v}\n\nProfit Share Will Be 50 / 50",
 "broker_q": "Okay ✅\n\nWhich Broker Are You Using? Please type broker name.",
 "details_q": "Okay ✅\nBroker: {v}\n\nNow Please Send Your Details:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nI am waiting for you...",
 "trust": "This platform is done with trust, and victory comes only with trust. ❤️",
 "trust_btn": "I Trust You ✅", "wait_btn": "Okay, Wait ⏳", "trust_q_btn": "How Can I Trust You? 🤔",
 "acc_done": "Thank you so much for trusting me and my team. ❤️\nYour details have been sent to my Owner.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nDaily 3 to 5 Signals\n\n1 Month - $50\n6 Months - $110\n1 Year - $160\nLifetime - $230",
 "vip_pay": "Okay ✅\nYour Plan: {v}\n\nPlease Send Your Payment. Send screenshot here.",
 "vip_wait": "Okay ✅\nI am waiting for you...",
 "trust_vip": "Thank you so much for trusting me and my team. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, I Will Send Payment ✅",
 "vip_done": "Thank you so much for trusting me and my team. ❤️\nScreenshot sent to my Owner.",
 "general": "Message sent to Owner ✅"
},
"fa": {
 "welcome": "Most Welcome To Green Pips Trading View 👋\n\nSelect Your Language",
 "choose_service": "Okay ✅\n\nWhich service do you want?\n1. Account Management Service\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nHow Much Is Your Account Equity?",
 "profit": "Okay ✅\nYour Equity: {v}\n\nProfit Share Will Be 50 / 50",
 "broker_q": "Okay ✅\n\nWhich Broker Are You Using? Please type broker name.",
 "details_q": "Okay ✅\nBroker: {v}\n\nNow Please Send Your Details:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nI am waiting for you...",
 "trust": "This platform is done with trust, and victory comes only with trust. ❤️",
 "trust_btn": "I Trust You ✅", "wait_btn": "Okay, Wait ⏳", "trust_q_btn": "How Can I Trust You? 🤔",
 "acc_done": "Thank you so much for trusting me and my team. ❤️\nYour details have been sent to my Owner.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nDaily 3 to 5 Signals\n\n1 Month - $50\n6 Months - $110\n1 Year - $160\nLifetime - $230",
 "vip_pay": "Okay ✅\nYour Plan: {v}\n\nPlease Send Your Payment. Send screenshot here.",
 "vip_wait": "Okay ✅\nI am waiting for you...",
 "trust_vip": "Thank you so much for trusting me and my team. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, I Will Send Payment ✅",
 "vip_done": "Thank you so much for trusting me and my team. ❤️\nScreenshot sent to my Owner.",
 "general": "Message sent to Owner ✅"
},
"es": {
 "welcome": "Bienvenido a Green Pips Trading View 👋\n\nSelecciona Tu Idioma",
 "choose_service": "Okay ✅\n\nQue servicio quieres?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nCuanto Es Tu Equity De Cuenta?",
 "profit": "Okay ✅\nTu Equity: {v}\n\nProfit Share Sera 50 / 50",
 "broker_q": "Okay ✅\n\nQue Broker Estas Usando? Escribe el nombre de tu broker.",
 "details_q": "Okay ✅\nBroker: {v}\n\nAhora Por Favor Envia Tus Detalles:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nTe estoy esperando...",
 "trust": "Esta plataforma se hace con confianza, y la victoria solo viene con confianza. ❤️",
 "trust_btn": "Confio En Ti ✅", "wait_btn": "Okay, Espera ⏳", "trust_q_btn": "Como Puedo Confiar En Ti? 🤔",
 "acc_done": "Muchas gracias por confiar en mi y en mi equipo. ❤️\nTus detalles han sido enviados a mi Owner.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nDiario 3-5 Senales\n\n1 Mes - $50\n6 Meses - $110\n1 Ano - $160\nDe Por Vida - $230",
 "vip_pay": "Okay ✅\nTu Plan: {v}\n\nPor Favor Envia Tu Pago. Envia captura aqui.",
 "vip_wait": "Okay ✅\nTe estoy esperando...",
 "trust_vip": "Muchas gracias por confiar en mi y en mi equipo. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Enviare El Pago ✅",
 "vip_done": "Muchas gracias. ❤️\nCaptura enviada a mi Owner.",
 "general": "Mensaje enviado al Owner ✅"
},
"vi": {
 "welcome": "Chao Mung Den Green Pips Trading View 👋\n\nVui Long Chon Ngon Ngu Cua Ban",
 "choose_service": "Okay ✅\n\nBan Muon Dich Vu Nao?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nEquity Tai Khoan Cua Ban La Bao Nhieu?",
 "profit": "Okay ✅\nEquity Cua Ban: {v}\n\nProfit Share Se La 50 / 50",
 "broker_q": "Okay ✅\n\nBan Dang Dung Broker Nao? Vui Long Nhap Ten Broker.",
 "details_q": "Okay ✅\nBroker: {v}\n\nBay Gio Vui Long Gui Chi Tiet Cua Ban:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nToi Dang Doi Ban...",
 "trust": "Nen tang nay duoc thuc hien voi su tin tuong, va chien thang chi den voi su tin tuong. ❤️",
 "trust_btn": "Toi Tin Ban ✅", "wait_btn": "Okay, Doi ⏳", "trust_q_btn": "Lam Sao Toi Co The Tin Ban? 🤔",
 "acc_done": "Cam on rat nhieu vi da tin tuong toi va doi cua toi. ❤️\nChi tiet cua ban da duoc gui cho Owner.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nHang Ngay 3-5 Tin Hieu\n\n1 Thang - $50\n6 Thang - $110\n1 Nam - $160\nTron Doi - $230",
 "vip_pay": "Okay ✅\nGoi Cua Ban: {v}\n\nVui Long Gui Thanh Toan. Gui anh chup man hinh o day.",
 "vip_wait": "Okay ✅\nToi Dang Doi Ban...",
 "trust_vip": "Cam on rat nhieu vi da tin tuong toi va doi cua toi. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Toi Se Gui Thanh Toan ✅",
 "vip_done": "Cam on rat nhieu. ❤️\nAnh chup man hinh da gui cho Owner.",
 "general": "Tin nhan da gui cho Owner ✅"
},
"id": {
 "welcome": "Selamat Datang di Green Pips Trading View 👋\n\nSilahkan Pilih Bahasa Anda",
 "choose_service": "Okay ✅\n\nLayanan Apa Yang Anda Inginkan?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nBerapa Equity Akun Anda?",
 "profit": "Okay ✅\nEquity Anda: {v}\n\nProfit Share Akan 50 / 50",
 "broker_q": "Okay ✅\n\nBroker Apa Yang Anda Gunakan? Ketik nama broker Anda.",
 "details_q": "Okay ✅\nBroker: {v}\n\nSekarang Kirim Detail Anda:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nSaya Menunggu Anda...",
 "trust": "Platform ini dilakukan dengan kepercayaan, dan kemenangan hanya datang dengan kepercayaan. ❤️",
 "trust_btn": "Saya Percaya ✅", "wait_btn": "Okay, Tunggu ⏳", "trust_q_btn": "Bagaimana Saya Bisa Percaya? 🤔",
 "acc_done": "Terima kasih banyak telah percaya pada saya dan tim saya. ❤️\nDetail Anda telah dikirim ke Owner saya.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nSetiap Hari 3-5 Sinyal\n\n1 Bulan - $50\n6 Bulan - $110\n1 Tahun - $160\nSeumur Hidup - $230",
 "vip_pay": "Okay ✅\nPlan Anda: {v}\n\nSilahkan Kirim Pembayaran Anda. Kirim screenshot di sini.",
 "vip_wait": "Okay ✅\nSaya Menunggu Anda...",
 "trust_vip": "Terima kasih banyak telah percaya pada saya dan tim saya. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Saya Akan Kirim Pembayaran ✅",
 "vip_done": "Terima kasih banyak. ❤️\nScreenshot dikirim ke Owner saya.",
 "general": "Pesan dikirim ke Owner ✅"
},
"bn": {
 "welcome": "Green Pips Trading View Te Swagotom 👋\n\nApnar Bhasha Select Korun",
 "choose_service": "Okay ✅\n\nApni Kon Service Chan?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nApnar Account Equity Koto?",
 "profit": "Okay ✅\nApnar Equity: {v}\n\nProfit Share Hobe 50 / 50",
 "broker_q": "Okay ✅\n\nApni Kon Broker Use Korchen? Broker Er Naam Likun.",
 "details_q": "Okay ✅\nBroker: {v}\n\nEkhon Apnar Details Pathan:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nAmi Apnar Jonno Opekkha Korchi...",
 "trust": "Ei platform bhoroshar sathe kora hoy, ar joy sudhu bhoroshar sathei ase. ❤️",
 "trust_btn": "Ami Bhorosha Kori ✅", "wait_btn": "Okay, Wait ⏳", "trust_q_btn": "Ami Apnake Kivabe Bhorosha Korbo? 🤔",
 "acc_done": "Amake ar amar team ke bhorosha korar jonno onek dhonnobad. ❤️\nApnar details amar Owner ke pathiye deya hoyeche.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nProtidin 3-5 Signals\n\n1 Mash - $50\n6 Mash - $110\n1 Bochor - $160\nLifetime - $230",
 "vip_pay": "Okay ✅\nApnar Plan: {v}\n\nPayment Pathan. Screenshot ekhane pathan.",
 "vip_wait": "Okay ✅\nAmi Apnar Jonno Opekkha Korchi...",
 "trust_vip": "Amake ar amar team ke bhorosha korar jonno onek dhonnobad. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Payment Pathacchi ✅",
 "vip_done": "Onek dhonnobad. ❤️\nScreenshot Owner ke pathiye deya hoyeche.",
 "general": "Message Owner ke pathiye deya hoyeche ✅"
},
"fr": {
 "welcome": "Bienvenue sur Green Pips Trading View 👋\n\nVeuillez selectionner votre langue",
 "choose_service": "Okay ✅\n\nQuel service voulez-vous?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nQuel Est Le Montant De Votre Compte?",
 "profit": "Okay ✅\nVotre Equity: {v}\n\nProfit Share Sera 50 / 50",
 "broker_q": "Okay ✅\n\nQuel Broker Utilisez-Vous? Tapez le nom de votre broker.",
 "details_q": "Okay ✅\nBroker: {v}\n\nVeuillez Envoyer Vos Details:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nJe vous attends...",
 "trust": "Cette plateforme se fait avec confiance, et la victoire vient seulement avec confiance. ❤️",
 "trust_btn": "Je Vous Fais Confiance ✅", "wait_btn": "Okay, J'attends ⏳", "trust_q_btn": "Comment Puis-Je Vous Faire Confiance? 🤔",
 "acc_done": "Merci beaucoup de nous faire confiance. ❤️\nVos details ont ete envoyes a mon Owner.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nQuotidien 3-5 Signaux\n\n1 Mois - $50\n6 Mois - $110\n1 An - $160\nA Vie - $230",
 "vip_pay": "Okay ✅\nVotre Plan: {v}\n\nVeuillez Envoyer Votre Paiement. Envoyez capture ici.",
 "vip_wait": "Okay ✅\nJe vous attends...",
 "trust_vip": "Merci beaucoup de nous faire confiance. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, J'enverrai Le Paiement ✅",
 "vip_done": "Merci beaucoup. ❤️\nCapture envoyee a mon Owner.",
 "general": "Message envoye a Owner ✅"
},
"ja": {
 "welcome": "Green Pips Trading View E Youkoso 👋\n\nGengo Wo Sentaku Shite Kudasai",
 "choose_service": "Okay ✅\n\nDono Service Ga Hoshii Desu Ka?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nAccount Equity Wa Ikura Desu Ka?",
 "profit": "Okay ✅\nAnata No Equity: {v}\n\nProfit Share Wa 50 / 50 Desu",
 "broker_q": "Okay ✅\n\nDono Broker Wo Tsukattemasu Ka? Broker No Namae Wo Kaite Kudasai.",
 "details_q": "Okay ✅\nBroker: {v}\n\nIma Detail Wo Okutte Kudasai:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nMatte Imasu...",
 "trust": "Kono platform wa shinrai de dekite imasu, soshite shouri wa shinrai dake de kimasu. ❤️",
 "trust_btn": "Shinjite Imasu ✅", "wait_btn": "Okay, Matte ⏳", "trust_q_btn": "Doushite Shinjirareru No? 🤔",
 "acc_done": "Watashi to team wo shinjite kurete arigatou. ❤️\nDetail wa Owner ni okuraremashita.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nMainichi 3-5 Signals\n\n1 Kagetsu - $50\n6 Kagetsu - $110\n1 Nen - $160\nLifetime - $230",
 "vip_pay": "Okay ✅\nAnata No Plan: {v}\n\nShiharai Wo Okutte Kudasai. Screenshot wo koko ni okutte kudasai.",
 "vip_wait": "Okay ✅\nMatte Imasu...",
 "trust_vip": "Watashi to team wo shinjite kurete arigatou. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Shiharai Shimasu ✅",
 "vip_done": "Arigatou. ❤️\nScreenshot wa Owner ni okuraremashita.",
 "general": "Message wa Owner ni okuraremashita ✅"
},
"ru": {
 "welcome": "Dobro Pozhalovat v Green Pips Trading View 👋\n\nPozhaluysta vyberite yazyk",
 "choose_service": "Okay ✅\n\nKakuyu uslugu vy khotite?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nSkolko Equity Vashego Scheta?",
 "profit": "Okay ✅\nVash Equity: {v}\n\nProfit Share Budet 50 / 50",
 "broker_q": "Okay ✅\n\nKakogo Brokera Vy Ispolzuete? Napishite nazvanie brokera.",
 "details_q": "Okay ✅\nBroker: {v}\n\nTeper Pozhaluysta Otpravte Vashi Detali:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nYa zhdu vas...",
 "trust": "Eta platforma sdelana s doveriem, i pobeda prikhodit tolko s doveriem. ❤️",
 "trust_btn": "Ya Doveryayu ✅", "wait_btn": "Okay, Zhdu ⏳", "trust_q_btn": "Kak Ya Mogu Vam Doveryat? 🤔",
 "acc_done": "Bolshoe spasibo za doverie mne i moey komande. ❤️\nVashi detali otpravleny Owner.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nEzhednevno 3-5 Signalov\n\n1 Mesyats - $50\n6 Mesyatsev - $110\n1 God - $160\nNa Vsyu Zhizn - $230",
 "vip_pay": "Okay ✅\nVash Plan: {v}\n\nPozhaluysta Otpravte Oplatu. Otpravte screenshot syuda.",
 "vip_wait": "Okay ✅\nYa zhdu vas...",
 "trust_vip": "Bolshoe spasibo za doverie mne i moey komande. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Otpravlyu Oplatu ✅",
 "vip_done": "Bolshoe spasibo. ❤️\nScreenshot otpravlen Owner.",
 "general": "Soobshchenie otpravleno Owner ✅"
},
"tr": {
 "welcome": "Green Pips Trading View'a Hos Geldiniz 👋\n\nLutfen Dilinizi Secin",
 "choose_service": "Okay ✅\n\nHangi Hizmeti Istiyorsunuz?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nHesap Bakiyeniz Ne Kadar?",
 "profit": "Okay ✅\nBakiyeniz: {v}\n\nKar Paylasimi 50 / 50 Olacak",
 "broker_q": "Okay ✅\n\nHangi Brokeri Kullaniyorsunuz? Broker Adini Yazın.",
 "details_q": "Okay ✅\nBroker: {v}\n\nSimdi Lutfen Detaylarinizi Gonderin:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nSizi Bekliyorum...",
 "trust": "Bu platform guven ile yapilir, ve zafer sadece guven ile gelir. ❤️",
 "trust_btn": "Sana Guveniyorum ✅", "wait_btn": "Okay, Bekliyorum ⏳", "trust_q_btn": "Sana Nasil Guvenebilirim? 🤔",
 "acc_done": "Bana ve ekibime guvendiginiz icin cok tesekkurler. ❤️\nDetaylariniz Owner'a gonderildi.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nGunluk 3-5 Sinyal\n\n1 Ay - $50\n6 Ay - $110\n1 Yil - $160\nOmur Boyu - $230",
 "vip_pay": "Okay ✅\nPlaniniz: {v}\n\nLutfen Odemenizi Gonderin. Ekran goruntusu gonderin.",
 "vip_wait": "Okay ✅\nSizi Bekliyorum...",
 "trust_vip": "Bana ve ekibime guvendiginiz icin cok tesekkurler. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Odeme Gonderiyorum ✅",
 "vip_done": "Cok tesekkurler. ❤️\nEkran goruntusu Owner'a gonderildi.",
 "general": "Mesaj Owner'a gonderildi ✅"
},
"hu": {
 "welcome": "Udvozollek A Green Pips Trading View-ban 👋\n\nValaszd Ki A Nyelved",
 "choose_service": "Okay ✅\n\nMelyik Szolgaltatast Szeretned?\n1. Account Management\n2. VIP Premium Signals",
 "acc_btn": "Account Management 📊", "vip_btn": "VIP Premium Signals 💎",
 "acc_welcome": "Most Welcome ✅\n\nMennyi A Szamla Equity-d?",
 "profit": "Okay ✅\nEquity-d: {v}\n\nProfit Share 50 / 50 Lesz",
 "broker_q": "Okay ✅\n\nMelyik Brokert Hasznalod? Ird Be A Broker Nevet.",
 "details_q": "Okay ✅\nBroker: {v}\n\nMost Kerlek Kuldd El A Részleteid:\n- MT4 / MT5 Login\n- Password\n- Server",
 "waiting": "Okay ✅\nVarok Rad...",
 "trust": "Ez a platform bizalommal keszul, es a gyozelem csak bizalommal jon. ❤️",
 "trust_btn": "Bizom Benned ✅", "wait_btn": "Okay, Varok ⏳", "trust_q_btn": "Hogy Bízhatok Benned? 🤔",
 "acc_done": "Nagyon koszonom, hogy bizol bennem es a csapatomban. ❤️\nA reszleteid el lettek kuldve az Owner-nek.",
 "vip_welcome": "Most Welcome ✅\n\nVIP Premium Signals:\nNaponta 3-5 Jelzes\n\n1 Honap - $50\n6 Honap - $110\n1 Ev - $160\nEletre Szolo - $230",
 "vip_pay": "Okay ✅\nA Terved: {v}\n\nKerlek Kuldd El A Fizetest. Kuldd El A Screenshot-ot Itt.",
 "vip_wait": "Okay ✅\nVarok Rad...",
 "trust_vip": "Nagyon koszonom, hogy bizol bennem es a csapatomban. ❤️",
 "okay_btn": "Okay ✅", "pay_btn": "Okay, Elkuldom A Fizetest ✅",
 "vip_done": "Nagyon koszonom. ❤️\nScreenshot el lett kuldve az Owner-nek.",
 "general": "Uzenet el lett kuldve az Owner-nek ✅"
},
}
def txt(lang, key):
    return T.get(lang, T["en"]).get(key, T["en"].get(key, ""))

async def notify_owner(context, user, text):
    try:
        await context.bot.send_message(chat_id=OWNER_ID, text=f"USER: @{user.username} | ID: {user.id} | {user.first_name}\n{text}")
    except:
        pass

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await notify_owner(context, user, "Ne Bot Start Kiya")
    kb = []
    row = []
    for code, name in LANGS.items():
        row.append(InlineKeyboardButton(name, callback_data=f"lang_{code}"))
        if l
