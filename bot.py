import telebot
from telebot import types

TOKEN = "9089886605:AAGoK0H_MBqJUtQ3NX1kGZFf0NY4A7mWLLQ"
bot = telebot.TeleBot(TOKEN)

# Foydalanuvchilar ballarini saqlash uchun vaqtinchalik baza
import json
import os
import random
import gspread
import time
from oauth2client.service_account import ServiceAccountCredentials
foydalanuvchi_testlari = {}
foydalanuvchilar_balli = {}
premium_users = set()
admin_holati = {}
def google_jadval_olish():
    try:
        creds_json = os.environ.get("GOOGLE_CREDENTIALS")
        if not creds_json:
            return None
        creds_dict = json.loads(creds_json)
        s = chr(47)
        scope = [
           "https:" + s + s + "spreadsheets" + ".google.com" + s + "feeds",
            "https:" + s + s + "www" + ".googleapis.com" + s + "auth" + s + "drive" 
        ]
        creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
        client = gspread.authorize(creds)
        return client.open("HuquqBotBaza").sheet1
    except Exception as e:
        print("Google Sheets ulanish xatosi:", e)
        return None

def bazani_yuklash():
    global foydalanuvchilar_balli, premium_users
    sheet = google_jadval_olish()
    if sheet:
        try:
            qatorlar = sheet.get_all_records()
            for q in qatorlar:
                uid = int(q["user_id"])
                foydalanuvchilar_balli[uid] = {
                    "ism": str(q["ism"]),
                    "ball": int(q["ball"]),
                    "takliflar": int(q["takliflar"])
                }
                if str(q["premium"]).lower() in ["true", "1", "ha"]:
                    premium_users.add(uid)
            return
        except Exception as e:
            print("Google Sheets o'qish xatosi:", e)

    if os.path.exists("baza.json"):
        with open("baza.json", "r", encoding="utf-8") as f:
            malumot = json.load(f)
            foydalanuvchilar_balli = {int(k): v for k, v in malumot.get("ballar", {}).items()}
            premium_users = set(malumot.get("premium", []))

def bazani_saqlash():
    with open("baza.json", "w", encoding="utf-8") as f:
        json.dump({"ballar": foydalanuvchilar_balli, "premium": list(premium_users)}, f, ensure_ascii=False, indent=4)

    sheet = google_jadval_olish()
    if sheet:
        try:
            yangi_qatorlar = [["user_id", "ism", "ball", "takliflar", "premium"]]
            for uid, info in foydalanuvchilar_balli.items():
                is_prem = "HA" if uid in premium_users else "YO'Q"
                yangi_qatorlar.append([uid, info.get("ism", "Foydalanuvchi"), info.get("ball", 0), info.get("takliflar", 0), is_prem])
            sheet.clear()
            sheet.update("A1", yangi_qatorlar)
        except Exception as e:
            print("Google Sheets yozish xatosi:", e)

bazani_yuklash()
# Test savollari bazasi
testlar = [
    {
        "savol": "1. Huquqshunoslik fanida «shaxs» tushunchasiga qanday ta'rif beriladi?",
        "variantlar": [
            "A) Jonli tabiatning biologik elementi",
            "B) Kundalik so'zlashuvda ishlatiladigan ijtimoiy mavjudot",
            "C) Ongli ravishda o'z faoliyatini boshqara oladigan, huquq va majburiyatlarga ega huquqiy munosabat ishtirokchisi",
            "D) Faqat O'zbekiston Respublikasi fuqaroligiga ega bo'lgan kishi"
        ],
        "togri": "C) Ongli ravishda o'z faoliyatini boshqara oladigan, huquq va majburiyatlarga ega huquqiy munosabat ishtirokchisi"
    },
    {
        "savol": "2. Quyidagilardan qaysi biri shaxs va jamiyat o‘rtasidagi «ma'naviy munosabatlar»ga misol bo‘ladi?",
        "variantlar": [
            "A) Mehnat va mulkiy munosabatlar",
            "B) Bilim olish, tarixiy meros hamda ilmiy-texnik yutuqlardan foydalanish",
            "C) Davlat organlariga murojaat qilish",
            "D) Shartnomaviy munosabatlar"
        ],
        "togri": "B) Bilim olish, tarixiy meros hamda ilmiy-texnik yutuqlardan foydalanish"
    },
    {
        "savol": "3. Alisher Navoiy 1464–1469-yillarda Samarqandda qaysi mashhur faqih huzurida fiqh ilmidan dars olgan?",
        "variantlar": [
            "A) Burhoniddin Marg'inoniy",
            "B) Abu Nasr Forobiy",
            "C) Xoja Fazlulloh Abullays",
            "D) Mahmud az-Zamaxshariy"
        ],
        "togri": "C) Xoja Fazlulloh Abullays"
    },
    {
        "savol": "4. Quyidagilardan qaysi biri «notijorat tashkilot» hisoblanadi?",
        "variantlar": [
            "A) Ulgurji savdo do'koni",
            "B) Qurilish tashkiloti",
            "C) Xayriya jamg'armasi",
            "D) Savdo sotuv bo'limi"
        ],
        "togri": "C) Xayriya jamg'armasi"
    },
    {
        "savol": "5. «Jamoa» va «jamiyat» tushunchalarining o‘zaro nisbati qaysi javobda to‘g‘ri ko‘rsatilgan?",
        "variantlar": [
            "A) Har qanday jamoa jamiyat hisoblanadi",
            "B) Har qanday jamoa ham jamiyat bo'lavermaydi, lekin istalgan jamiyat jamoa hisoblanadi",
            "C) Jamiyat va jamoa mutlaqo bir xil ma'noni anglatadi",
            "D) Jamiyatda biologik qonunlar ijtimoiy qonunlardan ustuvor turadi"
        ],
        "togri": "B) Har qanday jamoa ham jamiyat bo'lavermaydi, lekin istalgan jamiyat jamoa hisoblanadi"
    },
    {
        "savol": "6. Davlatning kelib chiqishiga doir «irrigatsiya nazariyasi»ning asosiy g‘oyasi va namoyandasi kim?",
        "variantlar": [
            "A) Foma Akvinskiy — davlat ilohiy iroda bilan vujudga kelgan",
            "B) K. Vitfogel — Sharqda yirik sug'orish inshootlarini qurish va boshqarish zarurati davlatni keltirib chiqargan",
            "C) L. Petrajitskiy — davlat insonlarning psixik ehtiyojlari mahsuli",
            "D) R. Filmer — davlat oilaning kengayishidan kelib chiqqan"
        ],
        "togri": "B) K. Vitfogel — Sharqda yirik sug'orish inshootlarini qurish va boshqarish zarurati davlatni keltirib chiqargan"
    },
    {
        "savol": "7. Quyidagilardan qaysi biri davlatning «tashqi funksiyalari» qatoriga kirmaydi?",
        "variantlar": [
            "A) Diplomatik munosabatlar o'rnatish",
            "B) Xalqaro savdoni rivojlantirish",
            "C) Mamlakat mudofaasini ta'minlash",
            "D) Ekologiyani asrash va huquqiy tartibotni saqlash"
        ],
        "togri": "D) Ekologiyani asrash va huquqiy tartibotni saqlash"
    },
    {
        "savol": "8. Noan'anaviy monarxiya boshqaruv shakliga ega bo‘lgan va qiroli 5 yilga saylanadigan davlat qaysi?",
        "variantlar": [
            "A) Qatar",
            "B) Vatikan",
            "C) Malayziya",
            "D) Norvegiya"
        ],
        "togri": "C) Malayziya"
    },
    {
        "savol": "9. Quyidagi davlatlardan qaysi biri boshqaruv shakliga ko‘ra «aralash respublika», tuzilish shakliga ko‘ra «unitar» davlat hisoblanadi?",
        "variantlar": [
            "A) Germaniya",
            "B) Fransiya",
            "C) AQSH",
            "D) Shveysariya"
        ],
        "togri": "B) Fransiya"
    },
    {
        "savol": "10. Boshqaruv shakliga ko‘ra «direktoriyali (kollegial) respublika» va tuzilish shakliga ko‘ra «federativ» davlat qaysi?",
        "variantlar": [
            "A) Avstriya",
            "B) Belgiya",
            "C) Shveysariya",
            "D) Niderlandiya"
        ],
        "togri": "C) Shveysariya"
    },
    {
        "savol": "11. Quyidagi davlatlardan qaysi biri boshqaruv shakliga ko‘ra «cheklangan monarxiya», tuzilish shakliga ko‘ra «federativ» davlat hisoblanadi?",
        "variantlar": [
            "A) Yaponiya va Buyuk Britaniya",
            "B) Kanada va Avstraliya",
            "C) Ispaniya va Shvetsiya",
            "D) Saudiya Arabistoni va Bruney"
        ],
        "togri": "B) Kanada va Avstraliya"
    },
    {
        "savol": "12. Quyidagi davlatlardan qaysi biri «teokratik prezidentlik respublikasi» boshqaruv shakliga ega?",
        "variantlar": [
            "A) Afg'oniston",
            "B) Eron",
            "C) Turkiya",
            "D) Iroq"
        ],
        "togri": "B) Eron"
    },
    {
        "savol": "13. Davlatlar o‘z suvereniteti va mustaqilligini saqlagan holda birlashgan, yagona hudud va fuqarolikka ega bo‘lmagan ittifoq nima deyiladi?",
        "variantlar": [
            "A) Unitar davlat",
            "B) Federativ davlat",
            "C) Konfederatsiya",
            "D) Cheklangan monarxiya"
        ],
        "togri": "C) Konfederatsiya"
    },
    {
        "savol": "14. «Demokratiya» so‘zining lug‘aviy ma'nosi va kelib chiqishi qaysi javobda to‘g‘ri berilgan?",
        "variantlar": [
            "A) Lotincha «yagona hokimiyat»",
            "B) Yunoncha «xalq hokimiyati»",
            "C) Arabcha «birlashgan jamoa»",
            "D) Lotincha «umumiy ish»"
        ],
        "togri": "B) Yunoncha «xalq hokimiyati»"
    },
    {
        "savol": "15. O‘zbekiston Respublikasi Konstitutsiyasining 1-moddasiga ko‘ra, O‘zbekiston qanday davlat?",
        "variantlar": [
            "A) Boshqaruvning prezidentlik shakliga ega federativ davlat",
            "B) Boshqaruvning respublika shakliga ega bo'lgan suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat",
            "C) Boshqaruvning parlamentar shakliga ega unitar davlat",
            "D) Boshqaruvning aralash shakliga ega konfederativ davlat"
        ],
        "togri": "B) Boshqaruvning respublika shakliga ega bo'lgan suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat"
    },
    {
        "savol": "16. Konstitutsiyaning 10-moddasiga binoan, O‘zbekiston xalqi nomidan kimlar ish olib borishi mumkin?",
        "variantlar": [
            "A) Faqat O'zbekiston Respublikasi Vazirlar Mahkamasi va Oliy sudi",
            "B) Faqat u saylagan O'zbekiston Respublikasi Oliy Majlisi va Prezidenti",
            "C) Barcha siyosiy partiyalar va jamoat birlashmalari",
            "D) Mahalliy hokimliklar va fuqarolarning o'zini o'zi boshqarish organlari"
        ],
        "togri": "B) Faqat u saylagan O'zbekiston Respublikasi Oliy Majlisi va Prezidenti"
    },
    {
        "savol": "17. O‘zbekiston Respublikasining xalqaro shartnomasida O‘zbekiston qonunida nazarda tutilganidan boshqacha qoidalar belgilangan bo‘lsa, qanday yo‘l tutiladi (15-modda)?",
        "variantlar": [
            "A) O'zbekiston Respublikasi qonuni qoidalari qo'llaniladi",
            "B) Xalqaro shartnoma bekor qilinadi",
            "C) O'zbekiston Respublikasining xalqaro shartnomasi qoidalari qo'llaniladi",
            "D) Umumxalq referendumi o'tkaziladi"
        ],
        "togri": "C) O'zbekiston Respublikasining xalqaro shartnomasi qoidalari qo'llaniladi"
        },
    {
        "savol": "18. Inson bilan davlat organlarining o‘zaro munosabatlarida yuzaga keladigan qonunchilikdagi barcha ziddiyatlar va noaniqliklar kimning foydasiga talqin etiladi (20-modda)?",
        "variantlar": [
            "A) Davlat organi foydasiga",
            "B) Inson foydasiga",
            "C) Sud qaroriga ko'ra davlat byudjeti foydasiga",
            "D) Mansabdor shaxs foydasiga"
        ],
        "togri": "B) Inson foydasiga"
    },
    {
        "savol": "19. Konstitutsiyaning 21-moddasiga ko‘ra, insonning huquq va erkinliklari qanday hollarda cheklanishi mumkin?",
        "variantlar": [
            "A) Mansabdor shaxslarning og'zaki buyrug'i bilan istalgan vaqtda",
            "B) Faqat qonunga muvofiq va konstitutsiyaviy tuzumni, aholining sog'lig'ini, ijtimoiy axloqni, boshqa shaxslarning huquqlarini himoya qilish, jamoat xavfsizligi va tartibini ta'minlash maqsadida",
            "C) Faqat favqulodda holat e'lon qilinganda cheklanmasdan",
            "D) Hech qanday holatda va hech qanday maqsadda cheklanishi mumkin emas"
        ],
        "togri": "B) Faqat qonunga muvofiq va konstitutsiyaviy tuzumni, aholining sog'lig'ini, ijtimoiy axloqni, boshqa shaxslarning huquqlarini himoya qilish, jamoat xavfsizligi va tartibini ta'minlash maqsadida"
    },
    {
        "savol": "20. Davlatning maqsad va funksiyalarini shakllantirish bo‘yicha «SMART» texnologiyasidagi «A» («attainable») harfi nimani anglatadi?",
        "variantlar": [
            "A) Aniq",
            "B) O'lchovli",
            "C) Erishsa bo'ladigan",
            "D) Vaqt bilan o'lchanadigan"
        ],
        "togri": "C) Erishsa bo'ladigan"
    }
]
konstitutsiya_moddalari = {
    1: "1-modda. O'zbekiston — boshqaruvning respublika shakliga ega bo'lgan suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat. Davlatning «O'zbekiston Respublikasi» va «O'zbekiston» degan nomlari bir ma'noni anglatadi.",
    2: "2-modda. Davlat xalq irodasini ifoda etib, uning manfaatlariga xizmat qiladi. Davlat organlari va mansabdor shaxslar jamiyat va fuqarolar oldida mas'uldirlar.",
    3: "3-modda. O'zbekiston Respublikasi o'zining milliy-davlat va ma'muriy-hududiy tuzilishini, davlat hokimiyati organlarining tizimini belgilaydi, ichki va tashqi siyosatini amalga oshiradi. O'zbekistonning davlat chegarasi va hududi daxlsiz va bo'linmasdir.",
    4: "4-modda. O'zbekiston Respublikasining davlat tili o'zbek tilidir. O'zbekiston Respublikasi o'z hududida istiqomat qiluvchi millat va elatlarning tillari, urf-odatlari va an'analari hurmat qilinishini ta'minlaydi, ularning rivojlanishi uchun sharoit yaratadi.",
    5: "5-modda. O'zbekiston Respublikasi qonun bilan tasdiqlanadigan o'z davlat ramzlari — bayrog'i, gerbi va madhiyasiga ega. Davlat ramzlari davlat himoyasidadir.",
    6: "6-modda. O'zbekiston Respublikasining poytaxti — Toshkent shahri.",
    7: "7-modda. Xalq davlat hokimiyatining birdan-bir manbaidir. O'zbekiston Respublikasida davlat hokimiyati xalq manfaatlarini ko'zlab va Konstitutsiya hamda uning asosida qabul qilingan qonunlar vakolat bergan organlar tomonidangina amalga oshiriladi.",
    8: "8-modda. O'zbekiston xalqini millatidan qat'i nazar, O'zbekiston Respublikasining fuqarolari tashkil etadi.",
    9: "9-modda. Jamiyat va davlat hayotining eng muhim masalalari xalq muhokamasiga taqdim etiladi, umumxalq ovoziga — referendumga qo'yiladi. O'zbekiston Respublikasida referendum o'tkazish tartibi qonun bilan belgilanadi.",
    10: "10-modda. O'zbekiston xalqi nomidan faqat u saylagan O'zbekiston Respublikasi Oliy Majlisi va Prezidenti ish olib borishi mumkin. Jamiyatning biron-bir qismi, siyosiy partiya, jamoat birlashmasi, ijtimoiy harakat yoki alohida shaxs O'zbekiston xalqi nomidan ish olib borishga haqli emas.",
    11: "11-modda. O'zbekiston Respublikasi davlat hokimiyatining tizimi — hokimiyatning qonun chiqaruvchi, ijro etuvchi va sud hokimiyatiga bo'linishi prinsipiga asoslanadi.",
    12: "12-modda. O'zbekiston Respublikasida ijtimoiy hayot siyosiy institutlar, mafkuralar va fikrlarning xilma-xilligi asosida rivojlanadi. Hech qaysi mafkura davlat mafkurasi sifatida o'rnatilishi mumkin emas.",
    13: "13-modda. O'zbekiston Respublikasida demokratiya umuminsoniy prinsiplarga asoslanadi, ularga ko'ra inson, uning hayoti, erkinligi, sha'ni, qadr-qimmati va boshqa ajralmas huquqlari oliy qadriyat hisoblanadi.",
    14: "14-modda. Davlat o'z faoliyatini inson farovonligini va jamiyatning barqaror rivojlanishini ta'minlash maqsadida qonuniylik, ijtimoiy adolat va birdamlik prinsiplari asosida amalga oshiradi.",
    15: "15-modda. O'zbekiston Respublikasida Konstitutsiya va qonunlarning ustunligi so'zsiz tan olinadi. Konstitutsiya mamlakatning butun hududida oliy yuridik kuchga ega, to'g'ridan-to'g'ri amal qiladi. Agar xalqaro shartnomada O'zbekiston qonunidagidan boshqacha qoidalar belgilangan bo'lsa, xalqaro shartnoma qoidalari qo'llaniladi.",
    16: "16-modda. Ushbu Konstitutsiyaning birorta qoidasi O'zbekiston Respublikasining huquq va manfaatlariga, asosiy prinsip va normalarga zarar yetkazadigan tarzda talqin etilishi mumkin emas. Birorta qonun yoki boshqa normativ-huquqiy hujjat Konstitutsiyaning prinsip va normalariga zid bo'lishi mumkin emas.",
    17: "17-modda. O'zbekiston Respublikasi xalqaro munosabatlarning to'la huquqli subyektidir. Tashqi siyosati davlatlarning suveren tengligi, kuch ishlatmaslik yoki kuch bilan tahdid qilmaslik, chegaralarning buzilmasligi, hududiy yaxlitligi, nizolarni tinch yo'l bilan hal etish, ichki ishlarga aralashmaslik prinsiplariga asoslanadi.",18: "18-modda. O'zbekiston Respublikasi davlatlar va xalqaro tashkilotlar bilan ikki va ko'p tomonlama munosabatlarni har taraflama rivojlantirishga qaratilgan tinchliksevar tashqi siyosatni amalga oshiradi.",
    19: "19-modda. O'zbekiston Respublikasida insonning huquq va erkinliklari e'tirof etiladi va kafolatlanadi. Inson huquq va erkinliklari har kimga tug'ilganidan boshlab tegishli bo'ladi. Barcha fuqarolar jinsi, irqi, millati, tili, dini, e'tiqodi, ijtimoiy kelib chiqishi, mavqeidan qat'i nazar, qonun oldida tengdirlar.",
    20: "20-modda. Insonning Konstitutsiya va qonunlarda mustahkamlab qo'yilgan huquq va erkinliklari daxlsizdir hamda ulardan sud qarorisiz mahrum etishga yoki ularni cheklab qo'yishga hech kim haqli emas. Inson bilan davlat organlarining o'zaro munosabatlarida yuzaga keladigan qonunchilikdagi barcha ziddiyatlar va noaniqliklar inson foydasiga talqin etiladi.",
    21: "21-modda. Har bir inson o'z shaxsini erkin kamol toptirish huquqiga ega. Insonning huquq va erkinliklari faqat qonunga muvofiq va faqat konstitutsiyaviy tuzumni, aholining sog'lig'ini, ijtimoiy axloqni, boshqa shaxslarning huquqlarini himoya qilish, jamoat xavfsizligini hamda jamoat tartibini ta'minlash maqsadida zarur bo'lgan doirada cheklanishi mumkin."
}
#ADMIN_ID = 8311257762 # <--- O'ZINGIZNING TELEGRAM ID RAQAMINGIZNI YOZING

# Foydalanuvchi qaysi savolda turganini bilish uchun
joriy_savol = {}
admin_holati = {}
viktorina_sana = {}
viktorina_holati = {}

def asosiy_menyu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("📚 Huquqiy testlar"), types.KeyboardButton("🎯 Kunlik viktorina"))
    markup.add(types.KeyboardButton("📖 Qonunchilik"), types.KeyboardButton("📊 Natijalarim"))
    markup.add(types.KeyboardButton("🏆 Reyting"), types.KeyboardButton("🤝 Do'stlarni taklif qilish"))
    markup.add(types.KeyboardButton("💎 Premium obuna"))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    qismlar = message.text.split()

    if not foydalanuvchilar_balli:
        bazani_yuklash()

    if user_id not in foydalanuvchilar_balli:
        foydalanuvchilar_balli[user_id] = {
            "ism": message.from_user.first_name or "Foydalanuvchi",
            "ball": 0,
            "takliflar": 0
        }
        if len(qismlar) > 1 and qismlar[1].isdigit():
            taklif_qilgan_id = int(qismlar[1])
            if taklif_qilgan_id != user_id and taklif_qilgan_id in foydalanuvchilar_balli:
                foydalanuvchilar_balli[taklif_qilgan_id]["ball"] += 15
                foydalanuvchilar_balli[taklif_qilgan_id]["takliflar"] = foydalanuvchilar_balli[taklif_qilgan_id].get("takliflar", 0) + 1
                try:
                    bot.send_message(
                        taklif_qilgan_id,
                        f"🎉 Tabriklaymiz! Sizning havolangiz orqali {message.from_user.first_name} botga qo'shildi va sizga +15 ball berildi!"
                    )
                except Exception:
                    pass
        bazani_saqlash()

    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! Huquq AI botiga xush kelibsiz!\nKerakli bo'limni tanlang:",
        reply_markup=asosiy_menyu()
    )

@bot.message_handler(commands=['admin'])
def admin_panel_ochish(message):
    if message.chat.id == ADMIN_ID:
        admin_holati.pop(ADMIN_ID, None)
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("📊 Statistika"), types.KeyboardButton("📢 Hammaga xabar yuborish"))
        markup.add(types.KeyboardButton("💎 Premium berish"), types.KeyboardButton("💰 Ball qo'shish"))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(
            message.chat.id,
            "⚙️ Admin boshqaruv paneliga xush kelibsiz!\n\nKerakli bo'limni tanlang:",
            parse_mode="Markdown",
            reply_markup=markup
        )

def savol_yuborish(chat_id, user_id):
    holat = foydalanuvchi_testlari.get(user_id)
    if holat and holat["indeks"] < len(holat["savollar"]):
        indeks = holat["indeks"]
        jami = len(holat["savollar"])
        savol_data = holat["savollar"][indeks]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for v in savol_data["variantlar"]:
            markup.add(types.KeyboardButton(v))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(
            chat_id,
            f"❓ Savol {indeks + 1} / {jami}:\n\n{savol_data['savol']}",
            parse_mode="Markdown",
            reply_markup=markup
        )

def kunlik_viktorina_boshlash(message):
    user_id = message.from_user.id
    bugun = time.strftime("%Y-%m-%d")

    if viktorina_sana.get(user_id) == bugun:
        bot.send_message(
            message.chat.id,
            "⏳ Siz bugungi Kunlik viktorinada qatnashib bo'ldingiz!\n\n"
            "Yangi 5 ta savol va +50 bonus ball imkoniyati ertaga ochiladi. Hozircha oddiy 📚 Huquqiy testlar bo'limida mashq qilishingiz mumkin.",
            parse_mode="Markdown"
        )
        return

    tanlangan = random.sample(testlar, min(5, len(testlar)))
    viktorina_holati[user_id] = {"savollar": tanlangan, "indeks": 0, "togri": 0}
    viktorina_sana[user_id] = bugun
    viktorina_savol_yuborish(message.chat.id, user_id)

def viktorina_savol_yuborish(chat_id, user_id):
    holat = viktorina_holati.get(user_id)
    if not holat:
        return
    idx = holat["indeks"]
    if idx >= len(holat["savollar"]):
        togri = holat["togri"]
        asosiy_ball = togri * 10
        bonus = 50 if togri == len(holat["savollar"]) else 0
        jami = asosiy_ball + bonus

        if user_id in foydalanuvchilar_balli:
            foydalanuvchilar_balli[user_id]["ball"] += jami
            bazani_saqlash()

        del viktorina_holati[user_id]
        xabar = (
            f"🏁 KUNLIK VIKTORINA YAKUNLANDI!\n\n"
            f"✅ To'g'ri javoblar: {togri} / {len(holat['savollar'])}\n"
            f"💰 Asosiy ball: +{asosiy_ball} ball\n"
        )
        if bonus > 0:
            xabar += f"🎉 SUPER BONUS (100% natija): +{bonus} ball\n"
        xabar += f"\n🏆 Jami qo'shildi: +{jami} ball"
        bot.send_message(chat_id, xabar, parse_mode="Markdown")
        return

    savol = holat["savollar"][idx]
    markup = types.InlineKeyboardMarkup(row_width=1)
    for i, variant in enumerate(savol["variantlar"]):
        markup.add(types.InlineKeyboardButton(variant, callback_data=f"vik_{idx}_{i}"))

    bot.send_message(
        chat_id,
        f"🎯 KUNLIK VIKTORINA ({idx + 1}/{len(holat['savollar'])})\n\n❓ {savol['savol']}",
        parse_mode="Markdown",
        reply_markup=markup
    )
    @bot.callback_query_handler(func=lambda call: call.data.startswith("vik_"))
def viktorina_javob(call):
    user_id = call.from_user.id
    holat = viktorina_holati.get(user_id)
    if not holat:
        bot.answer_callback_query(call.id, "Bu viktorina yakunlangan.")
        return

    qismlar = call.data.split("_")
    idx = int(qismlar[1])
    tanlov = int(qismlar[2])

    if idx != holat["indeks"]:
        bot.answer_callback_query(call.id, "Bu savolga javob berilgan.")
        return

    savol = holat["savollar"][idx]
    tanlangan_matn = savol["variantlar"][tanlov]
    togri_matn = savol["togri"]

    if tanlangan_matn == togri_matn:
        holat["togri"] += 1
        natija_matn = "✅ To'g'ri! (+10 ball)"
    else:
        natija_matn = f"❌ Noto'g'ri! To'g'ri javob: {togri_matn}"

    bot.edit_message_text(
        f"🎯 Savol {idx + 1}: {savol['savol']}\n\n{natija_matn}",
        call.message.chat.id,
        call.message.message_id,
        parse_mode="Markdown"
    )
    holat["indeks"] += 1
    viktorina_savol_yuborish(call.message.chat.id, user_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith(("ok_", "no_")))
def admin_javobi(call):
    action, uid_str = call.data.split("_")
    uid = int(uid_str)

    if action == "ok":
        premium_users.add(uid)
        bazani_saqlash()
        bot.send_message(uid, "🎉 Tabriklaymiz! Sizning 💎 Premium obunangiz muvaffaqiyatli faollashtirildi!")
        bot.edit_message_text(f"✅ Foydalanuvchi ({uid}) uchun Premium tasdiqlandi!", call.message.chat.id, call.message.message_id)
    else:
        bot.send_message(uid, "❌ Kechirasiz, yuborilgan to'lov cheki tasdiqlanmadi. Ma'lumotlarni tekshirib qayta yuboring.")
        bot.edit_message_text(f"❌ Foydalanuvchi ({uid}) cheki rad etildi.", call.message.chat.id, call.message.message_id)

@bot.message_handler(content_types=['photo'])
def check_qabul_qilish(message):
    bot.send_message(message.chat.id, "✅ Chek qabul qilindi! Admin tekshirib, tez orada Premium obunangizni faollashtiradi.")
    bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)

    ism = message.from_user.first_name
    username = f"@{message.from_user.username}" if message.from_user.username else "yo'q"

    markup = types.InlineKeyboardMarkup()
    btn_ok = types.InlineKeyboardButton("✅ Tasdiqlash", callback_data=f"ok_{message.chat.id}")
    btn_no = types.InlineKeyboardButton("❌ Rad etish", callback_data=f"no_{message.chat.id}")
    markup.add(btn_ok, btn_no)

    bot.send_message(
        ADMIN_ID,
        f"👤 Yangi to'lov cheki!\n\n"
        f"• Ism: {ism}\n"
        f"• Username: {username}\n"
        f"• ID: {message.chat.id}",
        parse_mode="Markdown",
        reply_markup=markup
    )

    if "Kunlik viktorina" in matn:
        kunlik_viktorina_boshlash(message)

    elif "Huquqiy testlar" in matn:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("📘 1-kun: Shaxs, jamiyat va davlat"))
        markup.add(types.KeyboardButton("🎲 Aralash testlar (10 ta)"))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "📚 Huquqiy testlar bo'limi\n\nYo'nalishni tanlang:", parse_mode="Markdown", reply_markup=markup)

    elif matn in ["📘 1-kun: Shaxs, jamiyat va davlat", "🎲 Aralash testlar (10 ta)"]:
        tanlangan = random.sample(testlar, len(testlar)) if "1-kun" in matn else random.sample(testlar, min(10, len(testlar)))
        foydalanuvchi_testlari[user_id] = {"savollar": tanlangan, "indeks": 0, "togri_soni": 0}
        savol_yuborish(message.chat.id, user_id)

    elif matn.startswith(("A)", "B)", "C)", "D)")):
        if user_id in foydalanuvchi_testlari:
            holat = foydalanuvchi_testlari[user_id]
            indeks = holat["indeks"]
            savollar_royxati = holat["savollar"]
            if indeks < len(savollar_royxati):
                togri_javob = savollar_royxati[indeks]["togri"]
                if matn == togri_javob:
                    foydalanuvchilar_balli[user_id]["ball"] += 10
                    holat["togri_soni"] += 1
                    bazani_saqlash()
                    bot.send_message(message.chat.id, "✅ To'g'ri! +10 ball qo'shildi.")
                else:
                    bot.send_message(message.chat.id, f"❌ Noto'g'ri!\nTo'g'ri javob: {togri_javob}")

                holat["indeks"] += 1
                if holat["indeks"] < len(savollar_royxati):
                    savol_yuborish(message.chat.id, user_id)
                else:
                    jami = len(savollar_royxati)
                    togri = holat["togri_soni"]
                    del foydalanuvchi_testlari[user_id]
                    bot.send_message(
                        message.chat.id,
                        f"🏁 Test yakunlandi!\n\n📊 Natija: {jami} tadan {togri} ta to'g'ri\n💰 Ball: +{togri * 10}\n🏆 Jami: {foydalanuvchilar_balli[user_id]['ball']} ball",
                        parse_mode="Markdown",
                        reply_markup=asosiy_menyu()
                    )

    elif "Qonunchilik" in matn:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("📘 1-kun: Konstitutsiya (1–21-m)"))
        markup.add(types.KeyboardButton("📖 Atamalar lug'ati"), types.KeyboardButton("🔍 Modda qidirish"))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "⚖️ Qonunchilik to'plami\n\nBo'limni tanlang yoki modda raqamini yozing:", parse_mode="Markdown", reply_markup=markup)

    elif matn == "📘 1-kun: Konstitutsiya (1–21-m)":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("I bob (1–6-moddalar)"), types.KeyboardButton("II bob (7–14-moddalar)"))
        markup.add(types.KeyboardButton("III–IV bob (15–18-moddalar)"), types.KeyboardButton("V bob (19–21-moddalar)"))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "📜 Konstitutsiya (1–21-moddalar)\n\nBobni tanlang:", parse_mode="Markdown", reply_markup=markup)

    elif matn == "I bob (1–6-moddalar)":
        bot.send_message(message.chat.id, "📌 I bob (1–6-m):\n\n" + "\n\n".join(konstitutsiya_moddalari[i] for i in range(1, 7)), parse_mode="Markdown")

    elif matn == "II bob (7–14-moddalar)":
        bot.send_message(message.chat.id, "📌 II bob (7–14-m):\n\n" + "\n\n".join(konstitutsiya_moddalari[i] for i in range(7, 15)), parse_mode="Markdown")

    elif matn == "III–IV bob (15–18-moddalar)":
        bot.send_message(message.chat.id, "📌 III–IV bob (15–18-m):\n\n" + "\n\n".join(konstitutsiya_moddalari[i] for i in range(15, 19)), parse_mode="Markdown")elif matn == "V bob (19–21-moddalar)":
        bot.send_message(message.chat.id, "📌 V bob (19–21-m):\n\n" + "\n\n".join(konstitutsiya_moddalari[i] for i in range(19, 22)), parse_mode="Markdown")

    elif matn == "📖 Atamalar lug'ati":
        bot.send_message(
            message.chat.id,
            "📖 Yuridik atamalar:\n\n"
            "• Shaxs — huquqiy munosabatlarning alohida ishtirokchisi.\n"
            "• Jamiyat — muayyan hududda birlashgan kishilar jamoasi.\n"
            "• Davlat — suverenitetga ega mustaqil siyosiy tashkilot.\n"
            "• Konfederatsiya — suverenitetini saqlagan davlatlar ittifoqi.\n"
            "• Pluralizm — fikrlar turli xilligi.\n"
            "• SMART — aniq, o'lchovli, erishsa bo'ladigan, hayotiy, vaqtli maqsad.",
            parse_mode="Markdown"
        )

    elif matn == "🔍 Modda qidirish":
        bot.send_message(message.chat.id, "🔍 Modda raqamini yozing (masalan: 15):", parse_mode="Markdown")

    elif matn.replace("-modda", "").strip().isdigit():
        modda_raqami = int(matn.replace("-modda", "").strip())
        if modda_raqami in konstitutsiya_moddalari:
            bot.send_message(message.chat.id, f"📜 {konstitutsiya_moddalari[modda_raqami]}", parse_mode="Markdown")
        else:
            bot.send_message(message.chat.id, f"⏳ {modda_raqami}-modda tez orada qo'shiladi! Hozircha 1–21-moddalar mavjud.", parse_mode="Markdown")

    elif "Natijalarim" in matn:
        user_info = foydalanuvchilar_balli.get(user_id, {"ism": message.from_user.first_name, "ball": 0, "takliflar": 0})
        ball = user_info.get("ball", 0)
        taklif = user_info.get("takliflar", 0)
        status = "💎 Premium obuna" if user_id in premium_users else "🆓 Oddiy tarif"
        daraja = "🏛 Oliy sudya" if ball >= 300 else ("👔 Advokat" if ball >= 150 else ("⚖️ Yurist maslahatchi" if ball >= 50 else "🎓 Huquqshunos talaba"))
        bot.send_message(
            message.chat.id,
            f"📊 Shaxsiy kabinet:\n\n👤 Ism: {user_info.get('ism')}\n🎖 Unvon: {daraja}\n💰 Ball: {ball} ball\n👥 Takliflar: {taklif} nafar\n⭐️ Tarif: {status}",
            parse_mode="Markdown"
        )

    elif "Reyting" in matn:
        saralangan = sorted(foydalanuvchilar_balli.items(), key=lambda x: x[1].get("ball", 0), reverse=True)
        reyting_matni = "🏆 Top-10 huquqshunoslar:\n\n"
        medallar = {1: "🥇", 2: "🥈", 3: "🥉"}
        mening_ornim = None
        for i, (uid, u) in enumerate(saralangan, 1):
            if uid == user_id:
                mening_ornim = i
            if i <= 10:
                reyting_matni += f"{medallar.get(i, f'{i}.')} {u.get('ism', 'Foydalanuvchi')} — {u.get('ball', 0)} ball\n"
        if mening_ornim:
            reyting_matni += f"\n📍 Sizning o'rningiz: {mening_ornim}-o'rin"
        bot.send_message(message.chat.id, reyting_matni, parse_mode="Markdown")

    elif "Premium obuna" in matn:
        if user_id in premium_users:
            bot.send_message(message.chat.id, "💎 Sizda Premium obuna faol! Barcha testlar va moddalar ochiq.", parse_mode="Markdown")
        else:
            matn_premium = (
                "💎 PREMIUM OBUNA:\n\n✅ Barcha yopiq testlar va moddalar\n✅ Cheksiz test ishlash\n\n"
                "💳 Narxi: oyiga 29 000 so'm\n📥 Karta: " + chr(96) + "5614681229045640" + chr(96) + " (Azimov Behruz)\n\n"
                "📸 To'lov qilgach, chek rasmini shu yerga yuboring!"
            )
            bot.send_message(message.chat.id, matn_premium, parse_mode="Markdown")

    elif "taklif qilish" in matn:
        bot_username = bot.get_me().username
        s = chr(47)
        havola = "https:" + s + s + "t" + ".me" + s + str(bot_username) + "?start=" + str(user_id)user_data = foydalanuvchilar_balli.get(user_id, {})
        taklif = user_data.get("takliflar", 0) if isinstance(user_data, dict) else 0
        ulashish_matni = "Huquq%20fanidan%20Milliy%20sertifikat%20va%20OTM%20imtihonlariga%20tayyorlaning%21"
        share_url = "https:" + s + s + "t" + ".me" + s + "share" + s + "url?url=" + havola + "&text=" + ulashish_matni
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("📤 Do'stlarga ulashish", url=share_url))
        bot.send_message(
            message.chat.id,
            f"🤝 DO'STLARNI TAKLIF QILISH\n\nHar bir do'stingiz uchun +15 ball!\n👥 Takliflar: {taklif} nafar\n\n🔗 Havolangiz:\n{havola}",
            parse_mode="Markdown",
            reply_markup=markup
        )

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot ishlamoqda!")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), SimpleHandler)
    server.serve_forever()

Thread(target=run_server).start()
bot.infinity_polling(timeout=10, long_polling_timeout=5)
    
        
