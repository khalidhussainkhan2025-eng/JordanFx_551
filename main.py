import os, asyncio
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz

BOT_TOKEN = os.environ.get("9095559212:AAFjpLT7rU5Cw6Yd6AJp21jqH7VHJBaob_w", "")
OWNER_ID = 8635272928
CHANNEL_ID = -1004456873702
VERSION = "V31-FINAL-ENGLISH"

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot V31 Running"

LANGS = {"en": "English", "ar": "Arabic", "fa": "Persian", "es": "Spanish", "vi": "Vietnamese", "id": "Indonesian", "bn": "Bengali", "fr": "French", "ja": "Japanese", "ru": "Russian", "tr": "Turkish", "hu": "Hungarian", "hi": "Hindi"}

KEYS = ["welcome_top", "choose_service", "acc_btn", "vip_btn", "acc_welcome", "profit_msg", "broker_q", "login_msg", "waiting", "reminder", "trust_guide", "trust_guide2", "trust_thanks", "owner_btn", "vip_welcome", "vip_pay", "vip_done", "general", "team_ready"]

D = {}
D["en"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Thank You Bro Which Service Do You Want?|Account Management|VIP Premium Signals|Ok How Much Is Your Account Equity Bro?|Ok Profit Share 50/50 Type Ok Bro|Which Broker Do You Use Bro?|Ok Bro Please Contact My Owner To Discuss Safely My Team Is Ready To Guide You Please Never Share Your Password With Bot|Ok Bro I Am Waiting For You|Hi Bro You Selected Account Management If You Want To Discuss My Owner Is Here My Team Is Waiting To Guide You No Pressure Bro|Look My Brother This Work Is Done Only With Trust If There Is No Trust This Work Will Not Work Please Keep Trust Me And My Team Work In Market 24 Hours And We Try To Give Good Result With Confirmed Signals But Trading Has Risk Profit Is Not Guaranteed|My Brother Me And My Team Try Our Best To Give Good Profit With Good Behaviour And Honest Work You Can Also Talk To My Owner No Problem Please Only Risk Money You Can Afford To Lose|Thank You So Much Thank You For Trusting Me And My Team We Will Try Our Best With Trust|Contact Owner|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Which Plan Do You Want?|Plan:{v} Talk To Owner For Payment Bro|Thanks Bro Contact Owner For VIP Owner: @JordanFx_551|Type /start|Ok Bro Please Contact My Owner My Team Is Waiting To Guide You"
D["ar"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|شكرا أخي أي خدمة تريد؟|إدارة الحساب|إشارات VIP المميزة|حسنا كم رصيد حسابك أخي؟|حسنا تقسيم الأرباح 50/50 اكتب حسنا أخي|أي وسيط تستخدم أخي؟|حسنا أخي تواصل مع مالكي للمناقشة بأمان فريقي جاهز لإرشادك لا ترسل كلمة السر للبوت أبدا|أنا أنتظرك أخي|أهلا أخي اخترت إدارة الحساب إذا أردت المناقشة مالكي هنا فريقي ينتظر إرشادك لا ضغط أخي|انظر أخي هذا العمل يتم فقط بالثقة إذا لم تكن هناك ثقة لن يعمل هذا العمل ثق بي أنا وفريقي نعمل في السوق 24 ساعة ونحاول إعطاء نتيجة جيدة لكن التداول فيه خطر والربح غير مضمون|أخي أنا وفريقي نحاول بذل قصارى جهدنا لإعطائك ربحا جيدا بسلوك جيد وعمل صادق يمكنك أيضا التحدث مع مالكي لا مشكلة|شكرا جزيلا شكرا لثقتك بي وبفريقي سنبذل قصارى جهدنا بالثقة|تواصل مع المالك|إشارات VIP المميزة يوميا 3-5 إشارات شهر واحد $50 6 أشهر $110 سنة واحدة $170 مدى الحياة $230 أي خطة تريد؟|الخطة:{v} تحدث مع المالك للدفع أخي|شكرا أخي تواصل مع المالك لـ VIP Owner: @JordanFx_551|اكتب /start|حسنا أخي تواصل مع مالكي فريقي ينتظر إرشادك"
D["fa"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|ممنون برادر کدام سرویس را می خواهی؟|مدیریت حساب|سیگنال های ویژه VIP|باشه موجودی حسابت چقدر است برادر؟|باشه تقسیم سود 50/50 بنویس باشه برادر|از کدام بروکر استفاده می کنی برادر؟|باشه برادر با مالکم تماس بگیر تا امن بحث کنی تیمم آماده راهنمایی است رمز را به ربات نفرست|منتظرت هستم برادر|سلام برادر مدیریت حساب را انتخاب کردی اگر می خواهی بحث کنی مالکم اینجاست تیمم منتظر راهنمایی است فشاری نیست برادر|نگاه کن برادرم این کار فقط با اعتماد انجام می شود اگر اعتماد نباشد این کار انجام نمی شود اعتماد کن من و تیمم 24 ساعت در بازار هستیم و تلاش می کنیم نتیجه خوب بدهیم اما ترید ریسک دارد سود تضمین نیست|برادرم من و تیمم تلاش می کنیم با رفتار خوب و کار صادقانه سود خوبی بدهیم می توانی با مالکم هم حرف بزنی مشکلی نیست|خیلی ممنون ممنون بابت اعتمادت به من و تیمم تلاش می کنیم با اعتماد بهترین باشیم|تماس با مالک|سیگنال های ویژه VIP روزانه 3-5 سیگنال 1 ماه $50 6 ماه $110 1 سال $170 مادام العمر $230 کدام پلن را می خواهی؟|پلن:{v} برای پرداخت با مالک حرف بزن برادر|ممنون برادر برای VIP با مالک تماس بگیر Owner: @JordanFx_551|بنویس /start|باشه برادر با مالکم تماس بگیر تیمم منتظر راهنمایی است"
D["es"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Gracias Hermano Que Servicio Quieres?|Gestion de Cuenta|Senales VIP Premium|Ok Cuanto Es El Equity De Tu Cuenta Hermano?|Ok Reparto De Beneficios 50/50 Escribe Ok Hermano|Que Broker Usas Hermano?|Ok Hermano Por Favor Contacta A Mi Owner Para Hablar Seguro Mi Equipo Esta Listo Para Guiarte Nunca Compartas Tu Contrasena Con El Bot|Ok Hermano Te Estoy Esperando|Hola Hermano Elegiste Gestion De Cuenta Si Quieres Hablar Mi Owner Esta Aqui Mi Equipo Espera Para Guiarte Sin Presion Hermano|Mira Hermano Este Trabajo Solo Se Hace Con Confianza Si No Hay Confianza No Funciona Confia En Mi Mi Equipo Trabaja 24 Horas En El Mercado Y Trata De Dar Buen Resultado Pero El Trading Tiene Riesgo La Ganancia No Esta Garantizada|Hermano Mi Equipo Y Yo Hacemos Lo Mejor Para Darte Buena Ganancia Con Buen Comportamiento Y Trabajo Honesto Tambien Puedes Hablar Con Mi Owner Sin Problema Solo Arriesga Dinero Que Puedas Perder|Muchas Gracias Gracias Por Confiar En Mi Y En Mi Equipo Haremos Lo Mejor Con Confianza|Contactar Owner|Senales VIP Premium Diario 3-5 Senales 1 Mes $50 6 Meses $110 1 Ano $170 De Por Vida $230 Que Plan Quieres?|Plan:{v} Habla Con El Owner Para El Pago Hermano|Gracias Hermano Contacta Al Owner Para VIP Owner: @JordanFx_551|Escribe /start|Ok Hermano Contacta A Mi Owner Mi Equipo Espera Para Guiarte"
D["vi"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Cam On Anh Ban Muon Dich Vu Nao?|Quan Ly Tai Khoan|Tin Hieu VIP Premium|Ok Von Tai Khoan Cua Ban Bao Nhieu Anh?|Ok Chia Loi Nhuan 50/50 Go Ok Anh|Ban Dung Broker Nao Anh?|Ok Anh Vui Long Lien He Owner Cua Toi De Thao Luan An Toan Doi Cua Toi San Sang Huong Dan Ban Dung Bao Gio Gui Mat Khau Cho Bot|Ok Anh Toi Dang Doi Ban|Chao Anh Ban Da Chon Quan Ly Tai Khoan Neu Muon Thao Luan Owner Cua Toi O Day Doi Cua Toi Dang Doi Huong Dan Ban Khong Ap Luc Anh|Nghe Nay Anh Cong Viec Nay Chi Lam Duoc Voi Niem Tin Neu Khong Co Niem Tin Se Khong Lam Duoc Hay Tin Toi Va Doi Cua Toi Lam Viec 24 Gio Tren Thi Truong Va Co Gang Cho Ket Qua Tot Nhung Trading Co Rui Ro Loi Nhuan Khong Duoc Dam Bao|Anh Toi Va Doi Cua Toi Co Gang Het Suc De Mang Lai Loi Nhuan Tot Voi Thai Do Tot Va Lam Viec Trung Thuc Ban Cung Co The Noi Chuyen Voi Owner Cua Toi Khong Van De Chi Nen Rui Ro So Tien Ban Co The Mat|Cam On Rat Nhieu Cam On Da Tin Toi Va Doi Cua Toi Chung Toi Se Co Gang Het Suc Voi Niem Tin|Lien He Owner|Tin Hieu VIP Premium Moi Ngay 3-5 Tin Hieu 1 Thang $50 6 Thang $110 1 Nam $170 Tron Doi $230 Ban Muon Goi Nao?|Goi:{v} Noi Chuyen Voi Owner De Thanh Toan Anh|Cam On Anh Lien He Owner Cho VIP Owner: @JordanFx_551|Go /start|Ok Anh Lien He Owner Cua Toi Doi Cua Toi Dang Doi Huong Dan Ban"
D["id"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Terima Kasih Bro Layanan Apa Yang Kamu Mau?|Manajemen Akun|Sinyal VIP Premium|Ok Berapa Equity Akun Kamu Bro?|Ok Bagi Hasil 50/50 Ketik Ok Bro|Broker Apa Yang Kamu Pakai Bro?|Ok Bro Silakan Hubungi Owner Saya Untuk Diskusi Aman Tim Saya Siap Membimbing Kamu Jangan Pernah Bagikan Password Ke Bot|Ok Bro Saya Menunggu Kamu|Hai Bro Kamu Memilih Manajemen Akun Jika Mau Diskusi Owner Saya Di Sini Tim Saya Menunggu Untuk Membimbing Kamu Tanpa Tekanan Bro|Lihat Bro Pekerjaan Ini Hanya Bisa Dengan Kepercayaan Jika Tidak Ada Kepercayaan Tidak Akan Jalan Percayalah Saya Dan Tim Saya Bekerja 24 Jam Di Market Dan Berusaha Memberi Hasil Bagus Tapi Trading Ada Risiko Profit Tidak Dijamin|Bro Saya Dan Tim Saya Berusaha Sebaik Mungkin Memberi Profit Bagus Dengan Sikap Baik Dan Kerja Jujur Kamu Juga Bisa Bicara Dengan Owner Saya Tidak Masalah Hanya Pakai Uang Yang Siap Hilang|Terima Kasih Banyak Terima Kasih Sudah Percaya Saya Dan Tim Saya Kami Akan Berusaha Terbaik Dengan Kepercayaan|Hubungi Owner|Sinyal VIP Premium Harian 3-5 Sinyal 1 Bulan $50 6 Bulan $110 1 Tahun $170 Seumur Hidup $230 Plan Mana Yang Kamu Mau?|Plan:{v} Bicara Dengan Owner Untuk Pembayaran Bro|Terima Kasih Bro Hubungi Owner Untuk VIP Owner: @JordanFx_551|Ketik /start|Ok Bro Hubungi Owner Saya Tim Saya Menunggu Untuk Membimbing Kamu"
D["bn"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|ধন্যবাদ ভাই কোন সার্ভিস চাও?|অ্যাকাউন্ট ম্যানেজমেন্ট|ভিআইপি প্রিমিয়াম সিগন্যাল|ওকে তোমার অ্যাকাউন্ট ইকুইটি কত ভাই?|ওকে প্রফিট শেয়ার 50/50 ওকে লেখো ভাই|তুমি কোন ব্রোকার ব্যবহার করো ভাই?|ওকে ভাই নিরাপদে কথা বলতে আমার ওনারকে কন্টাক্ট করো আমার টিম তোমাকে গাইড করতে রেডি বটকে কখনো পাসওয়ার্ড দিও না|ওকে ভাই আমি তোমার জন্য অপেক্ষা করছি|হাই ভাই তুমি অ্যাকাউন্ট ম্যানেজমেন্ট সিলেক্ট করেছো যদি কথা বলতে চাও আমার ওনার এখানে আছে আমার টিম তোমাকে গাইড করতে অপেক্ষা করছে কোনো চাপ নেই ভাই|দেখো ভাই এই কাজ শুধু বিশ্বাস দিয়ে হয় বিশ্বাস না থাকলে এই কাজ হবে না বিশ্বাস রাখো আমি আর আমার টিম 24 ঘণ্টা মার্কেটে থাকি আর ভালো রেজাল্ট দেওয়ার চেষ্টা করি কিন্তু ট্রেডিংয়ে রিস্ক আছে প্রফিট গ্যারান্টি নেই|ভাই আমি আর আমার টিম ভালো ব্যবহার আর সৎ কাজ দিয়ে ভালো প্রফিট দেওয়ার চেষ্টা করি তুমি আমার ওনারের সাথেও কথা বলতে পারো কোনো সমস্যা নেই শুধু সেই টাকা রিস্ক করো যা হারাতে পারবে|অনেক ধন্যবাদ আমাকে আর আমার টিমকে বিশ্বাস করার জন্য আমরা বিশ্বাস দিয়ে সেরা চেষ্টা করবো|ওনারকে কন্টাক্ট করো|ভিআইপি প্রিমিয়াম সিগন্যাল প্রতিদিন 3-5 সিগন্যাল 1 মাস $50 6 মাস $110 1 বছর $170 লাইফটাইম $230 কোন প্ল্যান চাও?|প্ল্যান:{v} পেমেন্টের জন্য ওনারের সাথে কথা বলো ভাই|ধন্যবাদ ভাই ভিআইপির জন্য ওনারকে কন্টাক্ট করো Owner: @JordanFx_551|লেখো /start|ওকে ভাই আমার ওনারকে কন্টাক্ট করো আমার টিম তোমাকে গাইড করতে অপেক্ষা করছে"
D["fr"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Merci Frere Quel Service Tu Veux?|Gestion De Compte|Signaux VIP Premium|Ok C Est Combien L Equity De Ton Compte Frere?|Ok Partage De Profit 50/50 Ecris Ok Frere|Quel Broker Tu Utilises Frere?|Ok Frere Contacte Mon Owner Pour Discuter En Securite Mon Equipe Est Prete A Te Guider Ne Partage Jamais Ton Mot De Passe Avec Le Bot|Ok Frere Je T Attends|Salut Frere Tu As Choisi Gestion De Compte Si Tu Veux Discuter Mon Owner Est La Mon Equipe Attend Pour Te Guider Sans Pression Frere|Regarde Frere Ce Travail Se Fait Seulement Avec La Confiance Sans Confiance Ca Ne Marche Pas Fais Moi Confiance Mon Equipe Travaille 24 Heures Sur Le Marche Et Essaie De Donner Bon Resultat Mais Le Trading A Du Risque Le Profit N Est Pas Garanti|Frere Mon Equipe Et Moi Faisons De Notre Mieux Pour Te Donner Bon Profit Avec Bon Comportement Et Travail Honnete Tu Peux Aussi Parler A Mon Owner Pas De Probleme Risque Seulement L Argent Que Tu Peux Perdre|Merci Beaucoup Merci De Faire Confiance A Moi Et Mon Equipe On Fera De Notre Mieux Avec Confiance|Contacter Owner|Signaux VIP Premium Quotidien 3-5 Signaux 1 Mois $50 6 Mois $110 1 An $170 A Vie $230 Quel Plan Tu Veux?|Plan:{v} Parle A L Owner Pour Le Paiement Frere|Merci Frere Contacte L Owner Pour VIP Owner: @JordanFx_551|Ecris /start|Ok Frere Contacte Mon Owner Mon Equipe Attend Pour Te Guider"
D["ja"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Arigato Bro Dono Service Ga Hoshii?|Account Kanri|VIP Premium Signal|Ok Account Equity Wa Ikura Bro?|Ok Profit Share 50/50 Ok To Kaite Bro|Dono Broker Wo Tsukattemasu Ka Bro?|Ok Bro Anzen Ni Hanasu Tame Ni Owner Ni Renraku Shite Kudasai Team Ga Guide Suru Junbi Ga Dekite Imasu Password Wo Bot Ni Okuranai De Kudasai|Ok Bro Matte Imasu|Hi Bro Account Kanri Wo Eranda Ne Hanasitai Nara Owner Ga Koko Ni Iru Yo Team Ga Guide Suru Tame Ni Matte Iru Yo Pressure Wa Nai Yo Bro|Mite Bro Kono Shigoto Wa Shinrai Dake De Dekiru Shinrai Ga Nakereba Dekinai Shinrai Shite Team Wa Market De 24 Jikan Hatarite Ite Yoi Kekka Wo Dasu Doryoku Shite Iru Kedo Trading Ni Wa Risk Ga Aru Profit Wa Hoshou Dekinai|Bro Boku To Team Wa Yoi Taido To Shoujiki Na Shigoto De Yoi Profit Wo Dasu Doryoku Shite Iru Owner To Mo Hanaseru Yo Mondai Nai Nakushitemo Daijoubu Na Okane Dake Risk Shite|Hontou Ni Arigato Boku To Team Wo Shinjite Kurete Arigato Shinrai De Saizen Wo Tsukusu Yo|Owner Ni Renraku|VIP Premium Signal Mainichi 3-5 Signal 1 Kagetsu $50 6 Kagetsu $110 1 Nen $170 Shougai $230 Dono Plan Ga Hoshii?|Plan:{v} Shiharai No Tame Ni Owner To Hanashite Bro|Arigato Bro VIP No Tame Ni Owner Ni Renraku Shite Owner: @JordanFx_551|Kaite /start|Ok Bro Owner Ni Renraku Shite Team Ga Guide Suru Tame Ni Matte Iru Yo"
D["ru"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Spasibo Brat Kakoy Servis Khochesh?|Upravlenie Schetom|VIP Premium Signaly|Ok Skolko Equity Tvoego Scheta Brat?|Ok Delenie Profita 50/50 Napishi Ok Brat|Kakogo Brokera Ty Ispolzuesh Brat?|Ok Brat Pozhaluysta Svyazhis S Moim Ownerom Dlya Bezopasnogo Obsuzhdeniya Moya Komanda Gotova Pomoch Nikogda Ne Otpravlyay Parol Botu|Ok Brat Ya Zhdu Tebya|Privet Brat Ty Vybral Upravlenie Schetom Esli Khochesh Obsudit Moy Owner Zdes Moya Komanda Zhdet Chtoby Pomoch Bez Davleniya Brat|Smotri Brat Eta Rabota Tolko Na Doverii Bez Doveriya Ne Budet Rabotat Ver Mne Moya Komanda Rabotaet 24 Chasa Na Rynke I Staraetsya Dat Horoshiy Rezultat No V Tradinge Est Risk Profit Ne Garantirovan|Brat Moya Komanda I Ya Staraemsya Dat Horoshiy Profit S Horoshim Otnosheniem I Chestnoy Rabotoy Ty Mozhesh Pogovorit S Moim Ownerom Net Problem Riskuy Tolko Dengami Kotorye Mozhesh Poteryat|Bolshoe Spasibo Spasibo Chto Verish Mne I Moey Komande My Postaraemsya Na Luchshee S Doveriem|Svyazatsya S Ownerom|VIP Premium Signaly Ezhednevno 3-5 Signalov 1 Mesyats $50 6 Mesyatsev $110 1 God $170 Na Vsegda $230 Kakoy Plan Khochesh?|Plan:{v} Pogovori S Ownerom Ob Oplate Brat|Spasibo Brat Svyazhis S Ownerom Dlya VIP Owner: @JordanFx_551|Napishi /start|Ok Brat Svyazhis S Moim Ownerom Moya Komanda Zhdet Chtoby Pomoch"
D["tr"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Tesekkurler Bro Hangi Hizmeti Istiyorsun?|Hesap Yonetimi|VIP Premium Sinyaller|Tamam Hesabinin Equity Ne Kadar Bro?|Tamam Kar Paylasimi 50/50 Yaz Ok Bro|Hangi Broker Kullaniyorsun Bro?|Tamam Bro Guvenli Konusmak Icin Owner Ile Iletisime Gec Ekibim Sana Rehberlik Icin Hazir Sifreni Asla Bota Gonderme|Tamam Bro Seni Bekliyorum Bro|Selam Bro Hesap Yonetimi Sectin Konusmak Istersen Ownerim Burada Ekibim Sana Rehberlik Icin Bekliyor Baski Yok Bro|Bak Kardesim Bu Is Sadece Guvenle Yapilir Guven Olmazsa Bu Is Olmaz Lutfen Guven Ben Ve Ekibim Piyasada 24 Saatiz Ve Iyi Sonuc Vermeye Calisiyoruz Ama Trading Risklidir Kar Garanti Degildir|Kardesim Ben Ve Ekibim Iyi Davranis Ve Durust Calisma Ile Iyi Kar Vermeye Calisiyoruz Owner Ile De Konusabilirsin Sorun Yok Sadece Kaybedebilecegin Parayi Risk Et|Cok Tesekkurler Bana Ve Ekibime Guvendigin Icin Tesekkurler Guvenle En Iyisini Yapacağız|Owner Ile Iletisime Gec|VIP Premium Sinyaller Gunluk 3-5 Sinyal 1 Ay $50 6 Ay $110 1 Yil $170 Omur Boyu $230 Hangi Plani Istiyorsun?|Plan:{v} Odeme Icin Owner Ile Konus Bro|Tesekkurler Bro VIP Icin Owner Ile Iletisime Gec Owner: @JordanFx_551|Yaz /start|Tamam Bro Owner Ile Iletisime Gec Ekibim Seni Bekliyor"
D["hu"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Koszi Bro Melyik Szolgaltatast Akarod?|Szamla Kezeles|VIP Premium Jelek|Ok Mennyi A Szamlad Equityd Bro?|Ok Profit Megosztas 50/50 Ird Hogy Ok Bro|Melyik Brokert Hasznalod Bro?|Ok Bro Kerlek Lepj Kapcsolatba Az Owneremmel Biztonsagos Beszélgeteshez A Csapatom Kesz Segiteni Soha Ne Kuldd El A Jelszavad A Botnak|Ok Bro Varlak Teged|Szia Bro A Szamla Kezelest Valasztottad Ha Beszélni Akarsz Az Ownerem Itt Van A Csapatom Var Hogy Segitsen Nyomas Nelkul Bro|Nezd Bro Ez A Munka Csak Bizalommal Mukodik Bizalom Nelkul Nem Mukodik Bizz Bennem A Csapatom 24 Orat Dolgozik A Piacon Es Probal Jo Eredmenyt Adni De A Trading Kockazatos A Profit Nem Garantalt|Bro En Es A Csapatom Mindent Megteszunk Hogy Jo Profitot Adjunk Jo Hozzaallassal Es Becsuletes Munkaval Az Owneremmel Is Beszélhetsz Nincs Gond Csak Annyi Penzt Kockaztass Amit El Birsz Vesziteni|Nagyon Koszi Koszi Hogy Bizol Bennem Es A Csapatomban Bizalommal A Legjobbat Fogjuk Nyujtani|Kapcsolat Owner|VIP Premium Jelek Naponta 3-5 Jel 1 Honap $50 6 Honap $110 1 Ev $170 Eletre Szolo $230 Melyik Csomagot Akarod?|Csomag:{v} Beszélj Az Ownerrel A Fizetesrol Bro|Koszi Bro Lepj Kapcsolatba Az Ownerrel VIP-ert Owner: @JordanFx_551|Ird /start|Ok Bro Lepj Kapcsolatba Az Owneremmel A Csapatom Var Hogy Segitsen"
D["hi"] = "Welcome to Green Pips Trading View Thanks for Message Type Ok Bro|Dhanyavad Bhai Kaun Si Service Chahiye?|Account Management|VIP Premium Signals|Ok Tumhare Account Ka Equity Kitna Hai Bhai?|Ok Profit Share 50/50 Ok Likho Bhai|Kaun Sa Broker Use Karte Ho Bhai?|Ok Bhai Safe Baat Karne Ke Liye Mere Owner Se Contact Karo Meri Team Guide Karne Ke Liye Ready Hai Bot Ko Kabhi Password Mat Bhejo|Ok Bhai Main Tumhara Wait Kar Raha Hu|Hi Bhai Tumne Account Management Select Kiya Hai Agar Baat Karni Hai To Mera Owner Yahan Hai Meri Team Guide Karne Ke Liye Wait Kar Rahi Hai Koi Pressure Nahi Bhai|Dekho Bhai Ye Kaam Sirf Bharose Se Hota Hai Bharosa Nahi Hoga To Ye Kaam Nahi Hoga Bharosa Rakho Main Aur Meri Team Market Me 24 Ghante Hote Hain Aur Achha Result Dene Ki Koshish Karte Hain Lekin Trading Me Risk Hai Profit Guarantee Nahi Hai|Bhai Main Aur Meri Team Achhe Behaviour Aur Imaandari Se Achha Profit Dene Ki Koshish Karte Hain Tum Mere Owner Se Bhi Baat Kar Sakte Ho Koi Problem Nahi Sirf Utna Paisa Risk Karo Jitna Lose Kar Sakte Ho|Bahut Bahut Dhanyavad Mujhe Aur Meri Team Par Bharosa Karne Ke Liye Hum Bharose Ke Saath Best Koshish Karenge|Owner Se Contact Karo|VIP Premium Signals Daily 3-5 Signals 1 Month $50 6 Months $110 1 Year $170 Lifetime $230 Kaun Sa Plan Chahiye?|Plan:{v} Payment Ke Liye Owner Se Baat Karo Bhai|Dhanyavad Bhai VIP Ke Liye Owner Se Contact Karo Owner: @JordanFx_551|Likho /start|Ok Bhai Mere Owner Se Contact Karo Meri Team Guide Karne Ke Liye Wait Kar Rahi Hai"

def T(lang, key):
    parts = D.get(lang, D["en"]).split("|")
    if len(parts) < len(KEYS):
        parts = parts + D["en"].split("|")[len(parts):]
    try:
        return parts[KEYS.index(key)]
    except Exception:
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

def channel_keyboard():
    return InlineKeyboardMarkup([[InlineKeyboardButton("Inbox / Contact Owner - Type HELP", url="https://t.me/JordanFx_551")]])

async def notify_owner(context, text):
    try:
        await context.bot.send_message(chat_id=OWNER_ID, text=text)
    except Exception as e:
        print(f"Owner notify fail: {e}")
    try:
        await context.bot.send_message(chat_id=CHANNEL_ID, text=text)
    except Exception as e:
        print(f"Channel notify fail: {e} - Make bot Admin in channel")

async def send_24h_reminder(bot, chat_id, lang, user_id):
    await asyncio.sleep(86400)
    try:
        await bot.send_message(chat_id=chat_id, text=T(lang, "reminder"), reply_markup=owner_keyboard(lang))
        print(f"24h reminder sent to {user_id}")
    except Exception as e:
        print(f"Reminder fail: {e}")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    context.user_data["step"] = "wait_ok"
    await update.message.reply_text(T("en", "welcome_top"))
    user = update.effective_user
    await notify_owner(context, f"New User Started\nName: {user.first_name}\nUsername: @{user.username}\nID: {user.id}")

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
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("1 Month $50", callback_data="vip_1Month")],
            [InlineKeyboardButton("6 Months $110", callback_data="vip_6Months")],
            [InlineKeyboardButton("1 Year $170", callback_data="vip_1Year")],
            [InlineKeyboardButton("Lifetime $230", callback_data="vip_Lifetime")],
        ])
        await q.edit_message_text(T(lang, "vip_welcome"), reply_markup=kb)
        return
    if data.startswith("vip_"):
        plan = data.replace("vip_", "")
        await q.edit_message_text(T(lang, "vip_pay").format(v=plan), reply_markup=owner_keyboard(lang))
        await notify_owner(context, f"VIP Interest\nUser: @{update.effective_user.username}\nPlan: {plan}")
        return

async def on_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "en")
    step = context.user_data.get("step", "")
    text_raw = update.message.text or ""
    text = text_raw.strip().lower()
    if text == "/start":
        await start(update, context)
        return
    if text == "stop":
        context.user_data["step"] = "stopped"
        await update.message.reply_text("Ok Bro No More Messages. Type /start if you want again.")
        return
    if text in ["help", "hi", "hello", "hey"]:
        await update.message.reply_text(T(lang, "general"), reply_markup=owner_keyboard(lang))
        return
    if step == "wait_ok":
        if "ok" in text:
            context.user_data["step"] = "lang"
            await update.message.reply_text("Select Your Language", reply_markup=lang_keyboard())
        else:
            await update.message.reply_text(T("en", "welcome_top"))
        return
    if "trust" in text or "how can i trust" in text:
        await update.message.reply_text(T(lang, "trust_guide"))
        await update.message.reply_text(T(lang, "trust_guide2"), reply_markup=owner_keyboard(lang))
        context.user_data["step"] = "trust_done"
        return
    if step == "balance":
        context.user_data["balance"] = text_raw
        context.user_data["step"] = "profit"
        await update.message.reply_text(T(lang, "profit_msg"))
        await notify_owner(context, f"Equity: {text_raw}\nUser: @{update.effective_user.username}")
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
        await update.message.reply_text(T(lang, "team_ready"), reply_markup=owner_keyboard(lang))
        await notify_owner(context, f"Broker: {text_raw}\nEquity: {context.user_data.get('balance', '')}\nUser: @{update.effective_user.username} ID: {update.effective_user.id}")
        asyncio.create_task(send_24h_reminder(context.bot, update.effective_chat.id, lang, update.effective_user.id))
        return
    if step == "vip":
        await update.message.reply_text(T(lang, "vip_welcome"))
        return
    if step == "trust_done":
        await update.message.reply_text(T(lang, "trust_thanks"), reply_markup=owner_keyboard(lang))
        return
    if step in ["waiting", ""]:
        await update.message.reply_text(T(lang, "general"))
        return

# ===== CHANNEL AUTO POSTS =====
async def post_to_channel(bot, text):
    try:
        await bot.send_message(chat_id=CHANNEL_ID, text=text, reply_markup=channel_keyboard())
        print(f"Channel post sent: {text[:30]}")
    except Exception as e:
        print(f"Channel post fail: {e}")

async def main():
    token = BOT_TOKEN or os.environ.get("BOT_TOKEN", "")
    if not token:
        print("BOT_TOKEN missing! Put BOT_TOKEN in Render Env")
        return
    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(on_button))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_msg))
    print(f"Bot {VERSION} Started")
    await application.initialize()
    await application.start()
    await application.updater.start_polling()

    # Scheduler - Asia/Karachi Time
    scheduler = AsyncIOScheduler(timezone=pytz.timezone("Asia/Karachi"))

    async def morning_post():
        await post_to_channel(application.bot, "Good Morning Guys Are You Ready? New Signals Coming Soon... Stay Ready With Green Pips Trading View")

    async def acc_mgmt_post():
        await post_to_channel(application.bot, "Hello Guys Account Management Is Open! If Your Account Is In Loss Or Stuck, Come Fast In Inbox. We Will Manage Your Account With 50/50 Profit Share. Type HELP And Come In Inbox @JordanFx_551")

    async def news_post():
        await post_to_channel(application.bot, "Guys Get Ready News Preparation Is Going On! Today News Will Have Strong Movement. Who Is Ready Type HELP And Come In Inbox. Green Pips Trading View")

    async def us_market_post():
        await post_to_channel(application.bot, "US Market Is OPEN Now! Market Is Running! Who Is Lucky And Ready To Work With Us Today? Lucky Clients Type HELP And Come In Inbox Fast. Account Management Is Open - Minimum Deposit $300 / $500 / $1000 / $2000 / $3000 / $5000 / $10000")

    async def night_post():
        await post_to_channel(application.bot, "Good Night To All My Friends Now You Take Rest And Relax. We Will Meet Tomorrow Morning. Green Pips Trading View")

    async def saturday_post():
        await post_to_channel(application.bot, "Happy Weekend To My All Dear Friends I Hope You All Are Fine. Today Is Weekend, Enjoy Your Weekend Well And Take Rest And Relax. We Will Meet Again On Monday With Strong Signals")

    async def sunday_post():
        await post_to_channel(application.bot, "Happy Sunday Guys Today Night Market Will Be Open! Friends My Advice Is This - Is Your Account Running In Loss? Is Your Account Stuck? If Any New Friend Wants To Come, Come Fast In Inbox. Minimum Deposit $300 / $500 / $1000 / $2000 / $3000 / $5000 / $10000. Type HELP And Come In Inbox @JordanFx_551")

    # Daily - Mon to Fri only for market posts, Night post daily
    scheduler.add_job(morning_post, 'cron', day_of_week='mon-fri', hour=6, minute=0)
    scheduler.add_job(acc_mgmt_post, 'cron', day_of_week='mon-fri', hour=11, minute=0)
    scheduler.add_job(news_post, 'cron', day_of_week='mon-fri', hour=15, minute=0)
    scheduler.add_job(us_market_post, 'cron', day_of_week='mon-fri', hour=18, minute=0)
    scheduler.add_job(night_post, 'cron', hour=23, minute=0)
    scheduler.add_job(saturday_post, 'cron', day_of_week='sat', hour=10, minute=0)
    scheduler.add_job(sunday_post, 'cron', day_of_week='sun', hour=12, minute=0)
    scheduler.start()
    print("Channel Scheduler Started")

    import threading
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000))), daemon=True).start()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
