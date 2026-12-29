import telebot
from telebot import types

TOKEN = "9089886605:AAGoK0H_MBqJUtQ3NX1kGZFf0NY4A7mWLLQ"
bot = telebot.TeleBot(TOKEN)

# Foydalanuvchilar ballarini saqlash uchun vaqtinchalik baza
import json
import os
import random
foydalanuvchi_testlari = {}

BAZA_FAYL = "baza.json"

def bazani_yuklash():
    if os.path.exists(BAZA_FAYL):
        with open(BAZA_FAYL, "r", encoding="utf-8") as f:
            data = json.load(f)
            ballar = {int(k): v for k, v in data.get("ballar", {}).items()}
            premium = set(data.get("premium", []))
            return ballar, premium
    return {}, set()

def bazani_saqlash():
    with open(BAZA_FAYL, "w", encoding="utf-8") as f:
        json.dump({
            "ballar": foydalanuvchilar_balli,
            "premium": list(premium_users)
        }, f, ensure_ascii=False, indent=4)

foydalanuvchilar_balli, premium_users = bazani_yuklash()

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
#ADMIN_ID = 8311257762 # <--- O'ZINGIZNING TELEGRAM ID RAQAMINGIZNI YOZING

# Foydalanuvchi qaysi savolda turganini bilish uchun
joriy_savol = {}
admin_holati = {}

def asosiy_menyu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("Huquqiy testlar"), types.KeyboardButton("Qonunchilik"))
    markup.add(types.KeyboardButton("Natijalarim"), types.KeyboardButton("Reyting"))
    markup.add(types.KeyboardButton("🤝 Do'stlarni taklif qilish"), types.KeyboardButton("Premium obuna"))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    qismlar = message.text.split()

    if user_id not in foydalanuvchilar_balli:
        foydalanuvchilar_balli[user_id] = {
            "ism": message.from_user.first_name,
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
                except:
                    pass
        bazani_saqlash()

    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! Huquq AI botiga xush kelibsiz!\nKerakli bo'limni tanlang:",
        reply_markup=asosiy_menyu()
    )

@bot.message_handler(commands=['admin'])
def admin_panel(message):
    if message.from_user.id != ADMIN_ID:
        return
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("📊 Statistika"), types.KeyboardButton("📢 Barchaga xabar yuborish"))
    markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
    bot.send_message(message.chat.id, "👨‍💻 Admin panelga xush kelibsiz:", reply_markup=markup)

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

@bot.message_handler(content_types=['text'])
def asosiy_handler(message):
    user_id = message.from_user.id
    matn = message.text

    if user_id not in foydalanuvchilar_balli:
        foydalanuvchilar_balli[user_id] = {"ism": message.from_user.first_name, "ball": 0, "takliflar": 0}

    if user_id == ADMIN_ID and admin_holati.get(user_id) == "xabar_kutish":
        admin_holati[user_id] = None
        if matn == "⬅️ Asosiy menyu":
            bot.send_message(message.chat.id, "Xabar yuborish bekor qilindi.", reply_markup=asosiy_menyu())
            return
        yuborildi = 0
        for uid in list(foydalanuvchilar_balli.keys()):
            try:
                bot.send_message(uid, matn)
                yuborildi += 1
            except:
                pass
        bot.send_message(message.chat.id, f"✅ Xabar {yuborildi} ta foydalanuvchiga muvaffaqiyatli yuborildi!", reply_markup=asosiy_menyu())
        return

    if matn == "⬅️ Asosiy menyu":
        admin_holati[user_id] = None
        bot.send_message(message.chat.id, "Asosiy menyu:", reply_markup=asosiy_menyu())

    elif matn == "📊 Statistika" and user_id == ADMIN_ID:
        jami = len(foydalanuvchilar_balli)
        bot.send_message(message.chat.id, f"👥 Botdagi jami obunachilar soni: {jami} nafar\n📝 Mavjud test savollari: {len(testlar)} ta")

    elif matn == "📢 Barchaga xabar yuborish" and user_id == ADMIN_ID:
        admin_holati[user_id] = "xabar_kutish"
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "✍️ Barcha obunachilarga yuboriladigan xabar matnini yozing:", reply_markup=markup)

    elif matn == "Huquqiy testlar":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("📘 1-kun: Shaxs, jamiyat va davlat"))
        markup.add(types.KeyboardButton("🎲 Aralash testlar (10 ta)"))
        markup.add(types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(
            message.chat.id,
            "📚 Huquqiy testlar bo'limi\n\nO'zingizga kerakli yo'nalishni tanlang:",
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif matn in ["📘 1-kun: Shaxs, jamiyat va davlat", "🎲 Aralash testlar (10 ta)"]:
        tanlangan = random.sample(testlar, len(testlar)) if "1-kun" in matn else random.sample(testlar, min(10, len(testlar)))
        foydalanuvchi_testlari[user_id] = {
            "savollar": tanlangan,
            "indeks": 0,
            "togri_soni": 0
        }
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
                        f"🏁 Test yakunlandi!\n\n"
                        f"📊 Natijangiz: {jami} ta savoldan {togri} tasi to'g'ri\n"
                        f"💰 Yig'ilgan ball: +{togri * 10} ball\n"
                        f"🏆 Umumiy ballingiz: {foydalanuvchilar_balli[user_id]['ball']} ball",
                        parse_mode="Markdown",
                        reply_markup=asosiy_menyu()
                    )
    # 2. QONUNCHILIK
    elif matn == "Qonunchilik":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton("📜 Konstitutsiya"), types.KeyboardButton("💼 Mehnat kodeksi"))
        markup.add(types.KeyboardButton("⚖️ Jinoyat kodeksi"), types.KeyboardButton("⬅️ Asosiy menyu"))
        bot.send_message(message.chat.id, "Qaysi hujjat haqida ma'lumot kerak?", reply_markup=markup)
    elif matn == "📜 Konstitutsiya":
        bot.send_message(message.chat.id, "📜 O'zbekiston Respublikasi Konstitutsiyasi — davlatning Asosiy qonuni bo'lib, 6 bo'lim, 27 bob va 155 moddadan iborat.")
    elif matn == "💼 Mehnat kodeksi":
        bot.send_message(message.chat.id, "💼 Mehnat kodeksi xodimlar va ish beruvchilar o'rtasidagi mehnat munosabatlarini tartibga soladi.")
    elif matn == "⚖️ Jinoyat kodeksi":
        bot.send_message(message.chat.id, "⚖️ Jinoyat kodeksi qanday ijtimoiy xavfli qilmishlar jinoyat ekanligini va ular uchun jazo choralarini belgilaydi.")

    # 3. NATIJALARIM
    elif matn == "Natijalarim":
        ball = foydalanuvchilar_balli[user_id]["ball"]
        bot.send_message(message.chat.id, f"📊 Sizning to'plagan ballingiz: {ball} ball")

    # 4. REYTING
    elif matn == "Reyting":
        saralangan = sorted(foydalanuvchilar_balli.values(), key=lambda x: x["ball"], reverse=True)
        reyting_matni = "🏆 Top foydalanuvchilar reytingi:\n\n"
        for i, u in enumerate(saralangan[:10], 1):
            reyting_matni += f"{i}. {u['ism']} — {u['ball']} ball\n"
        bot.send_message(message.chat.id, reyting_matni)

    # 5. PREMIUM OBUNA
    elif matn == "Premium obuna":
        bot.send_message(
            message.chat.id,
            "⭐️ Premium obuna imkoniyatlari:\n\n"
            "✅ 500+ huquqiy testlarga cheksiz kirish\n"
            "✅ Barcha kodekslar tahlili\n"
            "✅ Maxsus sertifikat\n\n"
            "💳 Narxi: oyiga 29 000 so'm\n"
            "📩 To'lov uchun karta: '5614681229045640' (Azimov Behruz)\n"
            "To'lov qilganingizdan so'ng, chek rasmini shu yerga yuboring:",
            parse_mode="Markdown"
        )
    elif "taklif qilish" in matn:
        bot_username = bot.get_me().username
        havola = f"https://t.me/{bot_username}?start={user_id}"
        user_data = foydalanuvchilar_balli.get(user_id, 0)
        taklif = user_data.get("takliflar", 0) if isinstance(user_data, dict) else 0
        bot.send_message(
            message.chat.id,
            f"🤝 Do'stlaringizni taklif qiling va har bir do'stingiz uchun +15 ball oling!\n\n"
            f"👥 Siz taklif qilganlar: {taklif} nafar\n\n"
            f"🔗 Sizning shaxsiy havolangiz:\n{havola}"
        )
ADMIN_ID = 8311257762


@bot.message_handler(content_types=['photo'])
def check_qabul_qilish(message):
    bot.send_message(message.chat.id, "✅ Chek qabul qilindi! Admin tekshirib, tez orada Premium obunani faollashtiradi.")
    bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)

    markup = types.InlineKeyboardMarkup()
    btn_ok = types.InlineKeyboardButton("✅ Tasdiqlash", callback_data=f"ok_{message.chat.id}")
    btn_no = types.InlineKeyboardButton("❌ Rad etish", callback_data=f"no_{message.chat.id}")
    markup.add(btn_ok, btn_no)

    bot.send_message(
        ADMIN_ID,
        f"👤 Yangi to'lov cheki!\nFoydalanuvchi ID: {message.chat.id}",
        parse_mode="Markdown",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith(("ok_", "no_")))
def admin_javobi(call):
    action, user_id = call.data.split("_")
    user_id = int(user_id)

    if action == "ok":
        premium_users.add(user_id)
        bazani_saqlash()
        bot.send_message(user_id, "🎉 Tabriklaymiz! Sizning Premium obunangiz muvaffaqiyatli faollashtirildi!")
        bot.edit_message_text(f"✅ Foydalanuvchi ({user_id}) uchun Premium tasdiqlandi!", call.message.chat.id, call.message.message_id, parse_mode="Markdown")
    else:
        bot.send_message(user_id, "❌ Kechirasiz, yuborilgan to'lov cheki tasdiqlanmadi. Ma'lumotlarni tekshirib qayta yuboring.")
        bot.edit_message_text(f"❌ Foydalanuvchi ({user_id}) cheki rad etildi.", call.message.chat.id, call.message.message_id, parse_mode="Markdown")
import os
from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler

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
bot.infinity_polling(timeout=10,long_polling_timeout=5)
